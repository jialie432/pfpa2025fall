"""
Quick comparison example - Compares shares data for a single ticker
"""

from compare_shares import compare_shares_data, create_side_by_side_comparison, save_comparison_to_csv

def quick_comparison(ticker='AAPL'):
    """
    Quick comparison of shares data
    
    Args:
        ticker (str): Stock ticker symbol
    """
    print(f"\n{'=' * 70}")
    print(f"QUICK SHARES COMPARISON FOR {ticker}")
    print(f"{'=' * 70}\n")
    
    # Create side-by-side comparison
    print("Creating side-by-side comparison...")
    comparison_df = create_side_by_side_comparison(ticker)
    
    if comparison_df is not None:
        # Save to CSV
        filename = save_comparison_to_csv(comparison_df, ticker, comparison_type='sidebyside')
        
        # Display preview
        print("\nPreview (first 15 rows):")
        print(comparison_df.head(15).to_string())
        
        print(f"\n✓ Full comparison saved to: {filename}")
    else:
        print("✗ No data available for comparison")

if __name__ == "__main__":
    import sys
    
    # Get ticker from command line or use default
    ticker = sys.argv[1].upper() if len(sys.argv) > 1 else 'AAPL'
    
    quick_comparison(ticker)

