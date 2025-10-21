"""
Example usage of Yahoo Finance downloaders
Demonstrates how to use both share count and balance sheet downloaders
"""

from download_shares import download_shares_full, save_to_csv as save_shares_to_csv
from download_balance_sheet import download_balance_sheet, download_all_balance_sheets, save_to_excel, save_to_csv as save_bs_to_csv

def example_share_count():
    """Example: Download historical share count"""
    print("=" * 60)
    print("EXAMPLE 1: Downloading Historical Share Count")
    print("=" * 60)
    
    ticker = 'AAPL'
    shares_data = download_shares_full(ticker)
    
    if shares_data is not None:
        # Save to CSV
        save_shares_to_csv(shares_data, ticker)
    
    return shares_data

def example_balance_sheet_annual():
    """Example: Download annual balance sheet"""
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Downloading Annual Balance Sheet")
    print("=" * 60)
    
    ticker = 'AAPL'
    annual_bs = download_balance_sheet(ticker, 'annual')
    
    if annual_bs is not None:
        # Save to CSV
        save_bs_to_csv(annual_bs, ticker, period='annual')
    
    return annual_bs

def example_balance_sheet_quarterly():
    """Example: Download quarterly balance sheet"""
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Downloading Quarterly Balance Sheet")
    print("=" * 60)
    
    ticker = 'AAPL'
    quarterly_bs = download_balance_sheet(ticker, 'quarterly')
    
    if quarterly_bs is not None:
        # Save to CSV
        save_bs_to_csv(quarterly_bs, ticker, period='quarterly')
    
    return quarterly_bs

def example_both_balance_sheets():
    """Example: Download both annual and quarterly balance sheets"""
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Downloading Both Annual & Quarterly Balance Sheets")
    print("=" * 60)
    
    ticker = 'TSLA'
    annual_bs, quarterly_bs = download_all_balance_sheets(ticker)
    
    if annual_bs is not None or quarterly_bs is not None:
        # Save to Excel with both sheets
        save_to_excel(annual_bs, quarterly_bs, ticker)
    
    return annual_bs, quarterly_bs

def example_multiple_companies():
    """Example: Download data for multiple companies"""
    print("\n" + "=" * 60)
    print("EXAMPLE 5: Downloading Data for Multiple Companies")
    print("=" * 60)
    
    tickers = ['AAPL', 'MSFT', 'GOOGL']
    
    for ticker in tickers:
        print(f"\n--- Processing {ticker} ---")
        
        # Download share count
        shares = download_shares_full(ticker)
        
        # Download balance sheet
        annual_bs = download_balance_sheet(ticker, 'annual')
        
        print()

def main():
    """
    Run all examples
    """
    print("\n" + "=" * 70)
    print("YAHOO FINANCE API - EXAMPLE USAGE DEMONSTRATIONS")
    print("=" * 70)
    
    # Example 1: Share count
    example_share_count()
    
    # Example 2: Annual balance sheet
    example_balance_sheet_annual()
    
    # Example 3: Quarterly balance sheet
    example_balance_sheet_quarterly()
    
    # Example 4: Both annual and quarterly
    example_both_balance_sheets()
    
    # Example 5: Multiple companies
    example_multiple_companies()
    
    print("\n" + "=" * 70)
    print("ALL EXAMPLES COMPLETED!")
    print("=" * 70)

if __name__ == "__main__":
    # Run specific example or all examples
    import sys
    
    if len(sys.argv) > 1:
        example_num = sys.argv[1]
        
        if example_num == '1':
            example_share_count()
        elif example_num == '2':
            example_balance_sheet_annual()
        elif example_num == '3':
            example_balance_sheet_quarterly()
        elif example_num == '4':
            example_both_balance_sheets()
        elif example_num == '5':
            example_multiple_companies()
        else:
            print("Invalid example number. Use 1-5 or run without arguments for all examples.")
    else:
        main()

