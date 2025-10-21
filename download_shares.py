"""
Download Historical Outstanding Share Count using Yahoo Finance API
Uses the get_shares_full() method to retrieve complete share count history
"""

import yfinance as yf
import pandas as pd
from datetime import datetime

def download_shares_full(ticker_symbol):
    """
    Download historical outstanding share count for a given ticker
    
    Args:
        ticker_symbol (str): Stock ticker symbol (e.g., 'AAPL', 'MSFT')
    
    Returns:
        pandas.DataFrame: Historical outstanding share count data
    """
    try:
        # Create ticker object
        ticker = yf.Ticker(ticker_symbol)
        
        # Get full historical share count data
        print(f"Downloading share count data for {ticker_symbol}...")
        shares_data = ticker.get_shares_full()
        
        if shares_data is None or shares_data.empty:
            print(f"No share count data available for {ticker_symbol}")
            return None
        
        print(f"Successfully retrieved {len(shares_data)} data points")
        print(f"\nDate range: {shares_data.index[0]} to {shares_data.index[-1]}")
        print(f"\nFirst few records:")
        print(shares_data.head())
        print(f"\nLast few records:")
        print(shares_data.tail())
        
        return shares_data
        
    except Exception as e:
        print(f"Error downloading data for {ticker_symbol}: {str(e)}")
        return None

def save_to_csv(data, ticker_symbol, output_dir="."):
    """
    Save share count data to CSV file
    
    Args:
        data (pandas.DataFrame): Share count data
        ticker_symbol (str): Stock ticker symbol
        output_dir (str): Directory to save the file
    """
    if data is None or data.empty:
        print("No data to save")
        return
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{output_dir}/{ticker_symbol}_shares_full_{timestamp}.csv"
    
    try:
        data.to_csv(filename)
        print(f"\nData saved to: {filename}")
    except Exception as e:
        print(f"Error saving file: {str(e)}")

def main():
    """
    Main function to demonstrate usage
    """
    # Example ticker symbols
    tickers = ['AAPL', 'MSFT', 'GOOGL']
    
    print("=" * 60)
    print("Yahoo Finance - Historical Outstanding Share Count Downloader")
    print("=" * 60)
    print()
    
    # Option 1: Use predefined tickers
    use_predefined = input("Use predefined tickers (AAPL, MSFT, GOOGL)? (y/n): ").strip().lower()
    
    if use_predefined == 'y':
        ticker_list = tickers
    else:
        # Option 2: User input
        ticker_input = input("Enter ticker symbol(s) separated by comma: ").strip().upper()
        ticker_list = [t.strip() for t in ticker_input.split(',')]
    
    # Download data for each ticker
    for ticker in ticker_list:
        print(f"\n{'=' * 60}")
        print(f"Processing: {ticker}")
        print(f"{'=' * 60}")
        
        shares_data = download_shares_full(ticker)
        
        if shares_data is not None:
            # Ask if user wants to save
            save_choice = input(f"\nSave {ticker} data to CSV? (y/n): ").strip().lower()
            if save_choice == 'y':
                save_to_csv(shares_data, ticker)
        
        print()

if __name__ == "__main__":
    main()

