"""
Download Balance Sheet Data using Yahoo Finance API
Retrieves both annual and quarterly balance sheet statements
"""

import yfinance as yf
import pandas as pd
from datetime import datetime

def download_balance_sheet(ticker_symbol, period='annual'):
    """
    Download balance sheet data for a given ticker
    
    Args:
        ticker_symbol (str): Stock ticker symbol (e.g., 'AAPL', 'MSFT')
        period (str): 'annual' or 'quarterly' for the type of balance sheet
    
    Returns:
        pandas.DataFrame: Balance sheet data
    """
    try:
        # Create ticker object
        ticker = yf.Ticker(ticker_symbol)
        
        # Get balance sheet data based on period
        if period.lower() == 'quarterly':
            print(f"Downloading quarterly balance sheet for {ticker_symbol}...")
            balance_sheet = ticker.quarterly_balance_sheet
        else:
            print(f"Downloading annual balance sheet for {ticker_symbol}...")
            balance_sheet = ticker.balance_sheet
        
        if balance_sheet is None or balance_sheet.empty:
            print(f"No balance sheet data available for {ticker_symbol}")
            return None
        
        print(f"Successfully retrieved balance sheet with {len(balance_sheet)} line items")
        print(f"Periods available: {len(balance_sheet.columns)}")
        print(f"\nDates covered: {balance_sheet.columns.tolist()}")
        
        # Display summary of key metrics
        print(f"\n{'=' * 60}")
        print("KEY BALANCE SHEET ITEMS:")
        print(f"{'=' * 60}")
        
        key_items = [
            'Total Assets',
            'Total Liabilities Net Minority Interest',
            'Stockholders Equity',
            'Current Assets',
            'Current Liabilities',
            'Cash And Cash Equivalents',
            'Total Debt',
            'Net Debt'
        ]
        
        for item in key_items:
            if item in balance_sheet.index:
                print(f"\n{item}:")
                print(balance_sheet.loc[item])
        
        return balance_sheet
        
    except Exception as e:
        print(f"Error downloading data for {ticker_symbol}: {str(e)}")
        return None

def download_all_balance_sheets(ticker_symbol):
    """
    Download both annual and quarterly balance sheets
    
    Args:
        ticker_symbol (str): Stock ticker symbol
    
    Returns:
        tuple: (annual_balance_sheet, quarterly_balance_sheet)
    """
    print(f"\n{'=' * 60}")
    print(f"Downloading ALL balance sheet data for {ticker_symbol}")
    print(f"{'=' * 60}\n")
    
    annual_bs = download_balance_sheet(ticker_symbol, 'annual')
    print("\n")
    quarterly_bs = download_balance_sheet(ticker_symbol, 'quarterly')
    
    return annual_bs, quarterly_bs

def save_to_csv(data, ticker_symbol, period='annual', output_dir="."):
    """
    Save balance sheet data to CSV file
    
    Args:
        data (pandas.DataFrame): Balance sheet data
        ticker_symbol (str): Stock ticker symbol
        period (str): 'annual' or 'quarterly'
        output_dir (str): Directory to save the file
    """
    if data is None or data.empty:
        print("No data to save")
        return
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{output_dir}/{ticker_symbol}_balance_sheet_{period}_{timestamp}.csv"
    
    try:
        data.to_csv(filename)
        print(f"\nData saved to: {filename}")
        return filename
    except Exception as e:
        print(f"Error saving file: {str(e)}")
        return None

def save_to_excel(annual_data, quarterly_data, ticker_symbol, output_dir="."):
    """
    Save both annual and quarterly balance sheets to a single Excel file
    
    Args:
        annual_data (pandas.DataFrame): Annual balance sheet data
        quarterly_data (pandas.DataFrame): Quarterly balance sheet data
        ticker_symbol (str): Stock ticker symbol
        output_dir (str): Directory to save the file
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{output_dir}/{ticker_symbol}_balance_sheets_{timestamp}.xlsx"
    
    try:
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            if annual_data is not None and not annual_data.empty:
                annual_data.to_excel(writer, sheet_name='Annual')
            if quarterly_data is not None and not quarterly_data.empty:
                quarterly_data.to_excel(writer, sheet_name='Quarterly')
        
        print(f"\nData saved to Excel file: {filename}")
        return filename
    except Exception as e:
        print(f"Error saving Excel file: {str(e)}")
        return None

def display_balance_sheet_summary(data, ticker_symbol, period='annual'):
    """
    Display a formatted summary of the balance sheet
    
    Args:
        data (pandas.DataFrame): Balance sheet data
        ticker_symbol (str): Stock ticker symbol
        period (str): 'annual' or 'quarterly'
    """
    if data is None or data.empty:
        return
    
    print(f"\n{'=' * 80}")
    print(f"{ticker_symbol} - {period.upper()} BALANCE SHEET SUMMARY")
    print(f"{'=' * 80}")
    
    # Get the most recent column (first column)
    if len(data.columns) > 0:
        most_recent = data.columns[0]
        print(f"\nMost Recent Period: {most_recent}\n")
        print(f"{'Item':<50} {'Value':>20}")
        print(f"{'-' * 70}")
        
        for index in data.index[:15]:  # Show first 15 items
            value = data.loc[index, most_recent]
            if pd.notna(value):
                print(f"{index:<50} {value:>20,.0f}")
    
    print(f"\n{'=' * 80}")
    print(f"Total line items: {len(data)}")
    print(f"Total periods: {len(data.columns)}")
    print(f"{'=' * 80}\n")

def main():
    """
    Main function to demonstrate usage
    """
    print("=" * 60)
    print("Yahoo Finance - Balance Sheet Downloader")
    print("=" * 60)
    print()
    
    # Get ticker from user
    ticker_input = input("Enter ticker symbol (e.g., AAPL): ").strip().upper()
    
    if not ticker_input:
        print("No ticker provided. Exiting.")
        return
    
    # Choose period type
    print("\nSelect period type:")
    print("1. Annual only")
    print("2. Quarterly only")
    print("3. Both (Annual & Quarterly)")
    choice = input("Enter choice (1-3): ").strip()
    
    annual_bs = None
    quarterly_bs = None
    
    if choice == '1':
        annual_bs = download_balance_sheet(ticker_input, 'annual')
        if annual_bs is not None:
            display_balance_sheet_summary(annual_bs, ticker_input, 'annual')
    elif choice == '2':
        quarterly_bs = download_balance_sheet(ticker_input, 'quarterly')
        if quarterly_bs is not None:
            display_balance_sheet_summary(quarterly_bs, ticker_input, 'quarterly')
    else:
        annual_bs, quarterly_bs = download_all_balance_sheets(ticker_input)
        if annual_bs is not None:
            display_balance_sheet_summary(annual_bs, ticker_input, 'annual')
        if quarterly_bs is not None:
            display_balance_sheet_summary(quarterly_bs, ticker_input, 'quarterly')
    
    # Save options
    print("\nSave options:")
    print("1. Save to CSV (separate files)")
    print("2. Save to Excel (single file with multiple sheets)")
    print("3. Both")
    print("4. Don't save")
    save_choice = input("Enter choice (1-4): ").strip()
    
    if save_choice in ['1', '3']:
        if annual_bs is not None:
            save_to_csv(annual_bs, ticker_input, 'annual')
        if quarterly_bs is not None:
            save_to_csv(quarterly_bs, ticker_input, 'quarterly')
    
    if save_choice in ['2', '3']:
        if annual_bs is not None or quarterly_bs is not None:
            save_to_excel(annual_bs, quarterly_bs, ticker_input)
    
    print("\nDone!")

if __name__ == "__main__":
    main()

