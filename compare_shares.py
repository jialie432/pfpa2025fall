"""
Compare Outstanding Shares Data from Multiple Sources
Compares share count from get_shares_full() with balance sheet data
"""

import yfinance as yf
import pandas as pd
from datetime import datetime
from download_shares import download_shares_full
from download_balance_sheet import download_balance_sheet, download_all_balance_sheets

def extract_shares_from_balance_sheet(balance_sheet_df, period_type='annual'):
    """
    Extract share-related fields from balance sheet
    
    Args:
        balance_sheet_df (pandas.DataFrame): Balance sheet data
        period_type (str): 'annual' or 'quarterly'
    
    Returns:
        pandas.DataFrame: Share count data from balance sheet
    """
    if balance_sheet_df is None or balance_sheet_df.empty:
        return None
    
    # Common field names for shares in balance sheet
    share_fields = [
        'Ordinary Shares Number',
        'Share Issued',
        'Common Stock Shares Outstanding',
        'Shares Outstanding',
        'Number Of Shares'
    ]
    
    shares_data = {}
    
    # Find which fields exist in the balance sheet
    for field in share_fields:
        if field in balance_sheet_df.index:
            shares_data[field] = balance_sheet_df.loc[field]
    
    if not shares_data:
        return None
    
    # Create DataFrame from found fields
    shares_df = pd.DataFrame(shares_data).T
    shares_df.index.name = 'Source_Field'
    
    # Add metadata
    shares_df_transposed = shares_df.T
    shares_df_transposed.index.name = 'Date'
    shares_df_transposed['Period_Type'] = period_type
    
    # Normalize timezone to avoid join issues
    if hasattr(shares_df_transposed.index, 'tz') and shares_df_transposed.index.tz is not None:
        shares_df_transposed.index = shares_df_transposed.index.tz_localize(None)
    
    return shares_df_transposed

def compare_shares_data(ticker_symbol):
    """
    Compare shares data from get_shares_full() and balance sheet
    
    Args:
        ticker_symbol (str): Stock ticker symbol
    
    Returns:
        pandas.DataFrame: Combined comparison data
    """
    print(f"\n{'=' * 70}")
    print(f"COMPARING SHARES DATA FOR {ticker_symbol}")
    print(f"{'=' * 70}\n")
    
    # 1. Get shares from get_shares_full()
    print("1. Downloading shares data using get_shares_full()...")
    shares_full = download_shares_full(ticker_symbol)
    
    if shares_full is not None:
        shares_full_df = pd.DataFrame(shares_full)
        shares_full_df.columns = ['Shares_Full_Method']
        shares_full_df.index.name = 'Date'
        # Normalize timezone
        if hasattr(shares_full_df.index, 'tz') and shares_full_df.index.tz is not None:
            shares_full_df.index = shares_full_df.index.tz_localize(None)
        print(f"   ✓ Retrieved {len(shares_full_df)} records")
    else:
        shares_full_df = pd.DataFrame()
        print("   ✗ No data available")
    
    # 2. Get shares from annual balance sheet
    print("\n2. Downloading annual balance sheet...")
    annual_bs = download_balance_sheet(ticker_symbol, 'annual')
    annual_shares = extract_shares_from_balance_sheet(annual_bs, 'annual')
    
    if annual_shares is not None:
        print(f"   ✓ Found share data in annual balance sheet")
    else:
        print("   ✗ No share data found in annual balance sheet")
    
    # 3. Get shares from quarterly balance sheet
    print("\n3. Downloading quarterly balance sheet...")
    quarterly_bs = download_balance_sheet(ticker_symbol, 'quarterly')
    quarterly_shares = extract_shares_from_balance_sheet(quarterly_bs, 'quarterly')
    
    if quarterly_shares is not None:
        print(f"   ✓ Found share data in quarterly balance sheet")
    else:
        print("   ✗ No share data found in quarterly balance sheet")
    
    # 4. Combine all data sources
    print("\n4. Combining data from all sources...")
    
    comparison_data = []
    
    # Process shares_full data
    if not shares_full_df.empty:
        for date, row in shares_full_df.iterrows():
            comparison_data.append({
                'Date': date,
                'Source': 'get_shares_full',
                'Period_Type': 'historical',
                'Share_Count': row['Shares_Full_Method'],
                'Field_Name': 'get_shares_full'
            })
    
    # Process annual balance sheet data
    if annual_shares is not None:
        for date, row in annual_shares.iterrows():
            for col in annual_shares.columns:
                if col != 'Period_Type' and pd.notna(row[col]):
                    comparison_data.append({
                        'Date': date,
                        'Source': 'balance_sheet',
                        'Period_Type': 'annual',
                        'Share_Count': row[col],
                        'Field_Name': col
                    })
    
    # Process quarterly balance sheet data
    if quarterly_shares is not None:
        for date, row in quarterly_shares.iterrows():
            for col in quarterly_shares.columns:
                if col != 'Period_Type' and pd.notna(row[col]):
                    comparison_data.append({
                        'Date': date,
                        'Source': 'balance_sheet',
                        'Period_Type': 'quarterly',
                        'Share_Count': row[col],
                        'Field_Name': col
                    })
    
    if not comparison_data:
        print("   ✗ No data to compare")
        return None
    
    # Create comparison DataFrame
    comparison_df = pd.DataFrame(comparison_data)
    comparison_df = comparison_df.sort_values('Date', ascending=False)
    comparison_df = comparison_df.reset_index(drop=True)
    
    print(f"   ✓ Combined {len(comparison_df)} total records")
    
    return comparison_df

def create_side_by_side_comparison(ticker_symbol):
    """
    Create a side-by-side comparison with dates aligned
    
    Args:
        ticker_symbol (str): Stock ticker symbol
    
    Returns:
        pandas.DataFrame: Side-by-side comparison
    """
    print(f"\n{'=' * 70}")
    print(f"CREATING SIDE-BY-SIDE COMPARISON FOR {ticker_symbol}")
    print(f"{'=' * 70}\n")
    
    # Get all data
    shares_full = download_shares_full(ticker_symbol)
    annual_bs = download_balance_sheet(ticker_symbol, 'annual')
    quarterly_bs = download_balance_sheet(ticker_symbol, 'quarterly')
    
    # Extract shares from balance sheets
    annual_shares = extract_shares_from_balance_sheet(annual_bs, 'annual')
    quarterly_shares = extract_shares_from_balance_sheet(quarterly_bs, 'quarterly')
    
    # Normalize timezone: convert all datetime indices to timezone-naive
    def normalize_timezone(df):
        """Remove timezone from datetime index"""
        if df is not None and not df.empty:
            if hasattr(df.index, 'tz') and df.index.tz is not None:
                df.index = df.index.tz_localize(None)
        return df
    
    if shares_full is not None:
        if hasattr(shares_full.index, 'tz') and shares_full.index.tz is not None:
            shares_full.index = shares_full.index.tz_localize(None)
    
    annual_shares = normalize_timezone(annual_shares)
    quarterly_shares = normalize_timezone(quarterly_shares)
    
    # Start with shares_full as base
    if shares_full is not None:
        result_df = pd.DataFrame(shares_full)
        result_df.columns = ['Shares_Full_Method']
    else:
        result_df = pd.DataFrame()
    
    # Add annual balance sheet shares
    if annual_shares is not None:
        for col in annual_shares.columns:
            if col != 'Period_Type':
                new_col_name = f'Annual_BS_{col}'
                if not result_df.empty:
                    result_df = result_df.join(annual_shares[[col]].rename(columns={col: new_col_name}), how='outer')
                else:
                    result_df = annual_shares[[col]].rename(columns={col: new_col_name})
    
    # Add quarterly balance sheet shares
    if quarterly_shares is not None:
        for col in quarterly_shares.columns:
            if col != 'Period_Type':
                new_col_name = f'Quarterly_BS_{col}'
                if not result_df.empty:
                    result_df = result_df.join(quarterly_shares[[col]].rename(columns={col: new_col_name}), how='outer')
                else:
                    result_df = quarterly_shares[[col]].rename(columns={col: new_col_name})
    
    if result_df.empty:
        print("   ✗ No data available for comparison")
        return None
    
    # Sort by date descending
    result_df = result_df.sort_index(ascending=False)
    result_df.index.name = 'Date'
    
    # Calculate differences if we have multiple columns
    if len(result_df.columns) > 1:
        # Add difference columns
        base_col = result_df.columns[0]
        for col in result_df.columns[1:]:
            diff_col_name = f'Diff_{col}_vs_{base_col}'
            result_df[diff_col_name] = result_df[col] - result_df[base_col]
            
            # Add percentage difference
            pct_col_name = f'Pct_Diff_{col}_vs_{base_col}'
            result_df[pct_col_name] = ((result_df[col] - result_df[base_col]) / result_df[base_col] * 100).round(2)
    
    print(f"   ✓ Created comparison with {len(result_df)} dates and {len(result_df.columns)} columns")
    
    return result_df

def save_comparison_to_csv(comparison_df, ticker_symbol, output_dir=".", comparison_type="detailed"):
    """
    Save comparison data to CSV
    
    Args:
        comparison_df (pandas.DataFrame): Comparison data
        ticker_symbol (str): Stock ticker symbol
        output_dir (str): Output directory
        comparison_type (str): Type of comparison ('detailed' or 'sidebyside')
    """
    if comparison_df is None or comparison_df.empty:
        print("No data to save")
        return None
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{output_dir}/{ticker_symbol}_shares_comparison_{comparison_type}_{timestamp}.csv"
    
    try:
        comparison_df.to_csv(filename)
        print(f"\n{'=' * 70}")
        print(f"✓ Comparison data saved to: {filename}")
        print(f"  Total records: {len(comparison_df)}")
        print(f"  Columns: {', '.join(comparison_df.columns.tolist())}")
        print(f"{'=' * 70}\n")
        return filename
    except Exception as e:
        print(f"Error saving file: {str(e)}")
        return None

def display_comparison_summary(comparison_df):
    """
    Display a summary of the comparison
    
    Args:
        comparison_df (pandas.DataFrame): Comparison data
    """
    if comparison_df is None or comparison_df.empty:
        return
    
    print(f"\n{'=' * 70}")
    print("COMPARISON SUMMARY")
    print(f"{'=' * 70}")
    
    if 'Source' in comparison_df.columns:
        # Detailed comparison format
        print(f"\nRecords by Source:")
        print(comparison_df['Source'].value_counts())
        
        if 'Period_Type' in comparison_df.columns:
            print(f"\nRecords by Period Type:")
            print(comparison_df['Period_Type'].value_counts())
        
        print(f"\n{'Date Range':<30} {'Earliest':<20} {'Latest':<20}")
        print(f"{'-' * 70}")
        print(f"{'All Sources':<30} {comparison_df['Date'].min()!s:<20} {comparison_df['Date'].max()!s:<20}")
    else:
        # Side-by-side comparison format
        print(f"\nDate Range: {comparison_df.index.min()} to {comparison_df.index.max()}")
        print(f"Total Dates: {len(comparison_df)}")
        print(f"Columns: {len(comparison_df.columns)}")
        
        print(f"\n{'Column':<40} {'Non-Null Count':<20} {'Mean':>20}")
        print(f"{'-' * 80}")
        for col in comparison_df.columns:
            if 'Diff' not in col and 'Pct' not in col:
                non_null = comparison_df[col].notna().sum()
                mean_val = comparison_df[col].mean()
                if pd.notna(mean_val):
                    print(f"{col:<40} {non_null:<20} {mean_val:>20,.0f}")
                else:
                    print(f"{col:<40} {non_null:<20} {'N/A':>20}")
    
    print(f"{'=' * 70}\n")

def main():
    """
    Main function
    """
    print("=" * 70)
    print("SHARES DATA COMPARISON TOOL")
    print("=" * 70)
    print("\nCompares outstanding shares data from:")
    print("  1. get_shares_full() method")
    print("  2. Annual balance sheet")
    print("  3. Quarterly balance sheet")
    print()
    
    # Get ticker from user
    ticker_input = input("Enter ticker symbol (e.g., AAPL): ").strip().upper()
    
    if not ticker_input:
        print("No ticker provided. Exiting.")
        return
    
    # Choose comparison type
    print("\nSelect comparison type:")
    print("1. Detailed comparison (all records in rows)")
    print("2. Side-by-side comparison (dates aligned in columns)")
    print("3. Both")
    choice = input("Enter choice (1-3): ").strip()
    
    if choice in ['1', '3']:
        # Detailed comparison
        comparison_df = compare_shares_data(ticker_input)
        if comparison_df is not None:
            display_comparison_summary(comparison_df)
            save_comparison_to_csv(comparison_df, ticker_input, comparison_type="detailed")
            
            # Show preview
            print("\nPreview of detailed comparison (first 20 rows):")
            print(comparison_df.head(20).to_string())
    
    if choice in ['2', '3']:
        # Side-by-side comparison
        sidebyside_df = create_side_by_side_comparison(ticker_input)
        if sidebyside_df is not None:
            display_comparison_summary(sidebyside_df)
            save_comparison_to_csv(sidebyside_df, ticker_input, comparison_type="sidebyside")
            
            # Show preview
            print("\nPreview of side-by-side comparison (first 10 rows):")
            print(sidebyside_df.head(10).to_string())
    
    print("\n" + "=" * 70)
    print("COMPARISON COMPLETE!")
    print("=" * 70)

if __name__ == "__main__":
    main()

