# Yahoo Finance Data Downloader

This project provides tools to download financial data using the Yahoo Finance API, including:
- Historical outstanding share count data using `get_shares_full()` method
- Balance sheet data (annual and quarterly)
- Comparison tool to analyze shares data from multiple sources

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Download Historical Share Count

Run the share count downloader:

```bash
python download_shares.py
```

Follow the prompts to:
1. Choose predefined tickers (AAPL, MSFT, GOOGL) or enter your own
2. View the downloaded data
3. Optionally save the data to CSV files

### Download Balance Sheet

Run the balance sheet downloader:

```bash
python download_balance_sheet.py
```

Follow the prompts to:
1. Enter a ticker symbol
2. Choose annual, quarterly, or both types of balance sheets
3. View key financial metrics
4. Save to CSV or Excel format

### Compare Shares Data

Run the shares comparison tool:

```bash
python compare_shares.py
```

Follow the prompts to:
1. Enter a ticker symbol
2. Choose comparison type (detailed or side-by-side)
3. View comparison analysis with differences and percentages
4. Save comparison results to CSV

### Programmatic Usage

You can also import and use the functions directly:

**Share Count:**
```python
from download_shares import download_shares_full, save_to_csv

# Download share count data
shares_data = download_shares_full('AAPL')

# Save to CSV
save_to_csv(shares_data, 'AAPL')
```

**Balance Sheet:**
```python
from download_balance_sheet import download_balance_sheet, download_all_balance_sheets, save_to_excel

# Download annual balance sheet
annual_bs = download_balance_sheet('AAPL', 'annual')

# Download quarterly balance sheet
quarterly_bs = download_balance_sheet('AAPL', 'quarterly')

# Download both
annual_bs, quarterly_bs = download_all_balance_sheets('AAPL')

# Save to Excel
save_to_excel(annual_bs, quarterly_bs, 'AAPL')
```

**Shares Comparison:**
```python
from compare_shares import compare_shares_data, create_side_by_side_comparison, save_comparison_to_csv

# Detailed comparison
comparison_df = compare_shares_data('AAPL')
save_comparison_to_csv(comparison_df, 'AAPL', comparison_type='detailed')

# Side-by-side comparison with differences
sidebyside_df = create_side_by_side_comparison('AAPL')
save_comparison_to_csv(sidebyside_df, 'AAPL', comparison_type='sidebyside')
```

## Features

**Share Count Downloader:**
- Download complete historical outstanding share count data
- Support for multiple ticker symbols
- Export data to CSV files with timestamps
- Error handling for invalid tickers or network issues
- Display summary statistics of downloaded data

**Balance Sheet Downloader:**
- Download annual and quarterly balance sheets
- View key financial metrics (assets, liabilities, equity, etc.)
- Export to CSV or Excel format
- Organized Excel output with separate sheets for annual and quarterly data
- Summary display of recent period data

**Shares Comparison Tool:**
- Compare shares data from `get_shares_full()` vs balance sheet
- Two comparison modes: detailed (all records) and side-by-side (aligned by date)
- Automatic calculation of differences and percentage differences
- Extract shares fields from both annual and quarterly balance sheets
- Comprehensive comparison summary statistics

## Example Output

**Share Count Data:**

The `get_shares_full()` method returns a pandas DataFrame with:
- Index: Date timestamps
- Column: Outstanding share count values

Sample output:
```
Date
2020-01-01    17001802000
2020-04-01    17254809000
2020-07-01    17250867000
...
```

**Balance Sheet Data:**

Returns a pandas DataFrame with:
- Index: Balance sheet line items (e.g., Total Assets, Cash, etc.)
- Columns: Different time periods (dates)

Sample output:
```
                                    2023-09-30      2022-09-30      2021-09-30
Total Assets                     352755000000    352583000000    351002000000
Current Assets                   143566000000    135405000000    134836000000
Cash And Cash Equivalents         29965000000     23646000000     34940000000
Stockholders Equity              62146000000     50672000000     63090000000
...
```

**Shares Comparison Data:**

Two output formats available:

1. **Detailed Comparison** (all records in rows):
```
Date                Source          Period_Type  Share_Count      Field_Name
2023-09-30         balance_sheet   annual       15550061000      Ordinary Shares Number
2023-09-30         get_shares_full historical   15550061000      get_shares_full
2023-06-30         balance_sheet   quarterly    15634232000      Ordinary Shares Number
2023-06-30         get_shares_full historical   15634232000      get_shares_full
...
```

2. **Side-by-Side Comparison** (aligned by date with differences):
```
Date           Shares_Full_Method  Annual_BS_Ordinary...  Diff_...  Pct_Diff_...
2023-09-30     15550061000         15550061000           0         0.00%
2023-06-30     15634232000         15634232000           0         0.00%
2022-09-30     15943425000         15943425000           0         0.00%
...
```

## Notes

- The availability of historical share count data varies by company
- Some companies may have limited or no share count history
- Data is sourced from Yahoo Finance and subject to their data availability

