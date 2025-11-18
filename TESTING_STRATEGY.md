# Testing Strategy & Test Matrix
**Generated:** November 17, 2025
**Purpose:** Define comprehensive manual and automated testing approach for the Automated Report Generator

---

## Testing Philosophy

**Goals:**
1. **Reliability**: Ensure report generation never silently fails or produces incorrect data
2. **Robustness**: Gracefully handle malformed inputs, missing files, and edge cases
3. **Maintainability**: Tests serve as executable documentation of expected behavior
4. **Regression Prevention**: Catch breaking changes before they reach users

**Coverage Targets:**
- **Unit Tests**: 80%+ code coverage for core logic
- **Integration Tests**: 100% coverage of critical paths (data → PDF → email)
- **Manual Tests**: Visual verification of PDF output quality

---

## Module-by-Module Test Matrix

### 1. DataValidator Module

#### Class: `DataValidator`

##### Method: `validate_csv_file(filepath: str) -> bool`

| Test ID | Scenario | Input | Expected Output | Test Type | Priority |
|---------|----------|-------|-----------------|-----------|----------|
| DV-01 | Valid CSV file | `sample_data/sales_data.csv` | `True` | Unit | P0 |
| DV-02 | File does not exist | `nonexistent.csv` | `False` + error log | Unit | P0 |
| DV-03 | File exists but not CSV | `report.pdf` | `False` + error log | Unit | P1 |
| DV-04 | CSV file is empty | `empty.csv` (0 bytes) | `False` + exception log | Unit | P1 |
| DV-05 | CSV with malformed syntax | `malformed.csv` (unclosed quotes) | `False` + exception log | Unit | P1 |
| DV-06 | Case-sensitive extension | `data.CSV` (uppercase) | `False` (current behavior) | Unit | P2 |
| DV-07 | Directory instead of file | `sample_data/` | `False` + error log | Unit | P2 |
| DV-08 | Symlink to valid CSV | `link_to_sales.csv` → `sales_data.csv` | `True` | Unit | P3 |
| DV-09 | File with no read permissions | `protected.csv` (chmod 000) | `False` + exception log | Unit | P2 |

**Implementation Notes:**
- Use `pytest` with `@pytest.fixture` for temporary test files
- Use `tmpdir` fixture for creating test files dynamically
- Mock `logger` to verify error messages without polluting test output

##### Method: `validate_dataframe(df: pd.DataFrame, required_columns: List[str]) -> tuple`

| Test ID | Scenario | Input DataFrame | Required Columns | Expected Output | Test Type | Priority |
|---------|----------|-----------------|------------------|-----------------|-----------|----------|
| DV-10 | Valid DataFrame with required cols | `pd.DataFrame({'a': [1,2], 'b': [3,4]})` | `['a', 'b']` | `(True, "")` | Unit | P0 |
| DV-11 | DataFrame missing required column | `pd.DataFrame({'a': [1,2]})` | `['a', 'b']` | `(False, "Missing required columns: {'b'}")` | Unit | P0 |
| DV-12 | Empty DataFrame | `pd.DataFrame()` | `[]` | `(False, "DataFrame is empty")` | Unit | P0 |
| DV-13 | None DataFrame | `None` | `[]` | `(False, "DataFrame is empty")` | Unit | P0 |
| DV-14 | No required columns specified | `pd.DataFrame({'a': [1,2]})` | `None` | `(True, "")` | Unit | P1 |
| DV-15 | Column with all null values | `pd.DataFrame({'a': [1,2], 'b': [None, None]})` | `['a']` | `(True, "")` + warning log | Unit | P1 |
| DV-16 | Extra columns beyond required | `pd.DataFrame({'a': [1], 'b': [2], 'c': [3]})` | `['a', 'b']` | `(True, "")` | Unit | P1 |
| DV-17 | Case-sensitive column names | `pd.DataFrame({'Name': [1]})` | `['name']` | `(False, "Missing...")` | Unit | P2 |

**Implementation Notes:**
- Test with various DataFrame sizes (1 row, 100 rows, 10k rows)
- Verify warning logs using `caplog` fixture
- Test with different data types (int, float, str, datetime, object)

##### Method: `clean_dataframe(df: pd.DataFrame) -> pd.DataFrame`

| Test ID | Scenario | Input DataFrame | Expected Output | Assertions | Test Type | Priority |
|---------|----------|-----------------|-----------------|------------|-----------|----------|
| DV-18 | Remove completely empty rows | `pd.DataFrame({'a': [1, None, 3], 'b': [2, None, 4]})` | 2 rows (row 1 removed) | `len(result) == 2` | Unit | P0 |
| DV-19 | Strip whitespace from strings | `pd.DataFrame({'name': [' Alice ', 'Bob  ']})` | `['Alice', 'Bob']` | `result['name'][0] == 'Alice'` | Unit | P0 |
| DV-20 | Preserve numeric columns | `pd.DataFrame({'val': [1.5, 2.7]})` | Unchanged | `result['val'].dtype == float` | Unit | P1 |
| DV-21 | Mixed types in string column | `pd.DataFrame({'x': [1, 'text', None]})` | `['1', 'text', 'nan']` | Verify str conversion | Unit | P1 |
| DV-22 | DataFrame with only empty rows | `pd.DataFrame({'a': [None, None]})` | Empty DataFrame | `len(result) == 0` | Unit | P2 |
| DV-23 | Preserve datetime columns | `pd.DataFrame({'date': [pd.Timestamp('2024-01-01')]})` | Datetime dtype preserved | `result['date'].dtype` check | Unit | P2 |

**Implementation Notes:**
- Verify row count before/after cleaning
- Check column dtypes are preserved (except string columns)
- Test with DataFrames containing 10k+ rows for performance

---

### 2. DataAggregator Module

#### Class: `DataAggregator`

##### Method: `load_csv(filename: str, required_columns: List[str]) -> Optional[pd.DataFrame]`

| Test ID | Scenario | Setup | Filename | Required Cols | Expected Result | Test Type | Priority |
|---------|----------|-------|----------|---------------|-----------------|-----------|----------|
| DA-01 | Load valid sales data | Create valid CSV | `sales_data.csv` | `['date', 'revenue']` | DataFrame with data | Unit | P0 |
| DA-02 | File not found | No file created | `missing.csv` | `[]` | `None` + error log | Unit | P0 |
| DA-03 | Missing required columns | CSV without 'revenue' | `incomplete.csv` | `['revenue']` | `None` + error log | Unit | P0 |
| DA-04 | Successful caching | Load same file twice | `data.csv` | `[]` | Both return same DataFrame | Unit | P1 |
| DA-05 | Empty CSV file | CSV with headers only | `empty.csv` | `[]` | `None` (empty after cleaning) | Unit | P1 |
| DA-06 | Whitespace in data | CSV with `" Value "` | `messy.csv` | `[]` | Whitespace stripped | Unit | P1 |

**Implementation Notes:**
- Use `tmpdir` to create test CSV files
- Verify logger calls using `mock.patch` or `caplog`
- Test caching behavior (load same file twice, verify it's the cached version)

##### Method: `aggregate_sales_data() -> Dict`

| Test ID | Scenario | Input CSV Content | Expected Metrics Keys | Assertions | Test Type | Priority |
|---------|----------|-------------------|----------------------|------------|-----------|----------|
| DA-10 | Complete sales data | Sample data (5 days) | All 8 keys present | `'total_revenue' in result` | Integration | P0 |
| DA-11 | Missing sales_data.csv | No file | Empty dict `{}` | `result == {}` | Integration | P0 |
| DA-12 | Sales data missing 'revenue' | CSV without revenue col | Empty dict `{}` | `result == {}` + error log | Integration | P0 |
| DA-13 | Sales data missing 'date' | CSV without date col | Empty dict `{}` | Exception + error log | Integration | P0 |
| DA-14 | Unparseable date format | `date: "invalid"` | Empty dict `{}` | Exception + error log | Integration | P1 |
| DA-15 | Negative revenue values | `revenue: -100` | Summed including negatives | `total_revenue < 0` possible | Integration | P2 |
| DA-16 | Missing optional 'region' | No region column | `revenue_by_region == {}` | Graceful degradation | Integration | P1 |
| DA-17 | Missing optional 'product' | No product column | `revenue_by_product == {}` | Graceful degradation | Integration | P1 |
| DA-18 | Missing optional 'quantity' | No quantity column | `total_quantity == 0` | Graceful degradation | Integration | P1 |
| DA-19 | Single row of data | 1-row CSV | Valid metrics | `avg_daily_revenue > 0` | Integration | P2 |
| DA-20 | Large dataset | 10,000 rows | Correct aggregations | Performance < 1s | Integration | P2 |

**Implementation Notes:**
- Create test CSV files with controlled data for predictable metric values
- Verify date range string format matches expected pattern
- Test groupby operations produce correct sums
- Validate dictionary keys and types

##### Method: `aggregate_customer_data() -> Dict`

| Test ID | Scenario | Input CSV Content | Expected Result | Assertions | Test Type | Priority |
|---------|----------|-------------------|-----------------|------------|-----------|----------|
| DA-30 | Complete customer data | Sample data (5 days) | 4 metrics returned | Keys: `total_new_customers`, etc. | Integration | P0 |
| DA-31 | Missing customer_data.csv | No file | Empty dict `{}` | `result == {}` | Integration | P0 |
| DA-32 | **Missing 'date' column** | CSV without date | **Exception raised** | ⚠️ **Critical bug** | Integration | P0 |
| DA-33 | Missing all optional columns | Only date column | All metrics = 0 | Graceful degradation | Integration | P1 |
| DA-34 | Non-numeric customer counts | `new_customers: "abc"` | Exception | TypeError + error log | Integration | P1 |

**Implementation Notes:**
- **DA-32 is a known bug**: Code doesn't check if 'date' exists before calling `pd.to_datetime()`
- Test should document this as expected failure until fixed
- Verify graceful handling of missing optional columns

##### Method: `aggregate_inventory_data() -> Dict`

| Test ID | Scenario | Input CSV Content | Expected Result | Assertions | Test Type | Priority |
|---------|----------|-------------------|-----------------|------------|-----------|----------|
| DA-40 | Complete inventory data | Sample data (13 items) | 4 metrics returned | Keys: `total_stock`, etc. | Integration | P0 |
| DA-41 | Missing inventory_data.csv | No file | Empty dict `{}` | `result == {}` | Integration | P0 |
| DA-42 | No low stock items | All status='OK' | `low_stock_items == 0` | Empty `low_stock_details` list | Integration | P1 |
| DA-43 | All low stock items | All status='LOW' | `low_stock_items == row_count` | Full `low_stock_details` list | Integration | P1 |
| DA-44 | Case-sensitive status | `status='low'` (lowercase) | Not counted as low stock | Verify case sensitivity | Integration | P1 |
| DA-45 | Missing all optional columns | Empty CSV (headers only) | All metrics = 0 or {} or [] | Graceful degradation | Integration | P1 |

**Implementation Notes:**
- Test case sensitivity of status filtering
- Verify `low_stock_details` contains correct dictionaries
- Test with various stock_level values (0, negative, very large)

---

### 3. ChartGenerator Module

#### Class: `ChartGenerator`

##### Method: `create_revenue_chart(revenue_by_region: Dict, filename: str) -> str`

| Test ID | Scenario | Input Data | Expected Behavior | Assertions | Test Type | Priority |
|---------|----------|------------|-------------------|------------|-----------|----------|
| CG-01 | Valid region data (4 regions) | `{'North': 1000, 'South': 1500, ...}` | PNG file created | File exists, size > 0 | Integration | P0 |
| CG-02 | Empty dictionary | `{}` | Handle gracefully | Return empty string or create empty chart | Integration | P1 |
| CG-03 | Single region | `{'North': 1000}` | Valid bar chart with 1 bar | File created | Integration | P1 |
| CG-04 | Very large revenue values | `{'North': 1e9}` | Chart renders, labels readable | Check file created | Integration | P2 |
| CG-05 | Zero revenue values | `{'North': 0, 'South': 0}` | Valid chart with zero-height bars | File created | Integration | P2 |
| CG-06 | Negative revenue values | `{'North': -500}` | Chart handles negative bars | File created | Integration | P2 |
| CG-07 | Region names with special chars | `{'North/East': 1000}` | Chart renders labels correctly | File created | Integration | P2 |
| CG-08 | Output directory doesn't exist | `output_dir='/nonexistent'` | Directory created automatically | Directory + file exist | Integration | P1 |
| CG-09 | No write permissions on output | `output_dir` read-only | Exception logged, return empty string | Error log present | Integration | P3 |

**Visual Regression Tests** (Manual or automated with image comparison):
| Test ID | Scenario | Validation Method | Priority |
|---------|----------|-------------------|----------|
| CG-V01 | Bar colors match brand | Visual inspection: `#2E86AB` | P1 |
| CG-V02 | Value labels positioned correctly | Labels appear above bars, centered | P1 |
| CG-V03 | Axis labels readable | X: "Region", Y: "Revenue ($)" | P1 |
| CG-V04 | Chart title present | "Revenue by Region" in bold | P1 |
| CG-V05 | Chart fits in PDF without clipping | When embedded at 5" width | P0 |

**Implementation Notes:**
- Use `tmpdir` for output directory
- Check file existence and size > 10KB (valid PNG)
- Consider image hash comparison for regression testing
- Verify `plt.close()` is called (no memory leaks)

##### Method: `create_product_chart(revenue_by_product: Dict, filename: str) -> str`

| Test ID | Scenario | Input Data | Expected Behavior | Assertions | Test Type | Priority |
|---------|----------|------------|-------------------|------------|-----------|----------|
| CG-20 | Valid product data (3 products) | `{'Widget A': 1000, ...}` | PNG pie chart created | File exists, size > 0 | Integration | P0 |
| CG-21 | Single product | `{'Widget A': 1000}` | Pie chart with 1 slice (100%) | File created | Integration | P1 |
| CG-22 | Equal revenue distribution | All products same revenue | Equal-sized pie slices | File created | Integration | P2 |
| CG-23 | One product dominates (99%) | `{'A': 9900, 'B': 100}` | Readable labels despite size difference | File created | Integration | P2 |

##### Method: `create_daily_trend_chart(daily_revenue: Dict, filename: str) -> str`

| Test ID | Scenario | Input Data | Expected Behavior | Assertions | Test Type | Priority |
|---------|----------|------------|-------------------|------------|-----------|----------|
| CG-30 | Valid daily data (5 days) | `{Timestamp('2024-01-01'): 1000, ...}` | PNG line chart created | File exists | Integration | P0 |
| CG-31 | Single day | `{Timestamp('2024-01-01'): 1000}` | Chart with single point | File created | Integration | P1 |
| CG-32 | Unsorted dates | Dates in random order | Chart sorts dates chronologically | File created, dates in order | Integration | P1 |
| CG-33 | 365 days of data | Full year | Chart readable, not overcrowded | File created | Integration | P2 |

---

### 4. PDFReportGenerator Module

#### Class: `PDFReportGenerator`

##### Method: `add_metrics_table(metrics: Dict, title: str)`

| Test ID | Scenario | Input Metrics | Expected Behavior | Assertions | Test Type | Priority |
|---------|----------|---------------|-------------------|------------|-----------|----------|
| PDF-01 | Numeric values | `{'total': 1000, 'average': 250.5}` | Table with formatted numbers | Row count = len(metrics) + 1 | Unit | P0 |
| PDF-02 | Revenue metrics auto-format | `{'revenue': 1000}` with "Revenue" in title | Values show as `$1,000` | Dollar sign present | Unit | P0 |
| PDF-03 | Non-revenue numbers | `{'count': 1000}` | Values show as `1,000` (no $) | No dollar sign | Unit | P1 |
| PDF-04 | String values | `{'name': 'Test', 'date': '2024-01-01'}` | Strings displayed as-is | No formatting errors | Unit | P1 |
| PDF-05 | Nested dictionaries | `{'data': {'nested': 1}}` | Nested dicts skipped | No nested data in table | Unit | P1 |
| PDF-06 | Empty metrics dict | `{}` | Table with header only | 1 row (header) | Unit | P1 |
| PDF-07 | Very long metric names | `{'very_long_metric_name_here': 1}` | Name wraps or truncates | No table overflow | Unit | P2 |

##### Method: `add_image(image_path: str, width: float, height: float)`

| Test ID | Scenario | Image Path | Expected Behavior | Assertions | Test Type | Priority |
|---------|----------|------------|-------------------|------------|-----------|----------|
| PDF-20 | Valid image file | `output/chart.png` | Image added to story | Image in story array | Unit | P0 |
| PDF-21 | Image file not found | `nonexistent.png` | Warning logged, skip image | Warning in log, no exception | Unit | P0 |
| PDF-22 | Image too tall (> 4") | Large image (6" height) | Image scaled down to 4" max | Height constraint applied | Unit | P1 |
| PDF-23 | Maintain aspect ratio | 10" x 5" image at 5" width | Height becomes 2.5" | Aspect ratio preserved | Unit | P1 |

##### Method: `add_alert_table(items: List[Dict], title: str)`

| Test ID | Scenario | Input Items | Expected Behavior | Assertions | Test Type | Priority |
|---------|----------|-------------|-------------------|------------|-----------|----------|
| PDF-30 | Valid alert items | `[{'product': 'A', 'stock': 10}, ...]` | Red-styled table created | Table in story | Unit | P0 |
| PDF-31 | Empty items list | `[]` | No table added | Nothing added to story | Unit | P0 |
| PDF-32 | Inconsistent dict keys | `[{'a': 1}, {'b': 2}]` | Uses keys from first item | Missing keys show as empty | Unit | P2 |

##### Method: `build() -> bool`

| Test ID | Scenario | Story Contents | Expected Behavior | Assertions | Test Type | Priority |
|---------|----------|----------------|-------------------|------------|-----------|----------|
| PDF-40 | Valid story elements | Title, tables, images | PDF file created | File exists, size > 0 | Integration | P0 |
| PDF-41 | Empty story | `self.story = []` | PDF created (blank pages?) | File exists or error | Integration | P1 |
| PDF-42 | ReportLab exception | Invalid story element | Return `False`, log error | `result == False` | Integration | P1 |
| PDF-43 | No write permissions | Output path read-only | Return `False`, log error | `result == False` | Integration | P2 |

---

### 5. EmailSender Module

#### Class: `EmailSender`

##### Method: `load_config(config_path: str) -> Dict`

| Test ID | Scenario | Setup | Expected Config Source | Assertions | Test Type | Priority |
|---------|----------|-------|------------------------|------------|-----------|----------|
| ES-01 | Config file exists | Create `email_config.json` | Load from file | Config from file | Unit | P0 |
| ES-02 | Config file not found | No file | Load from env vars | Config from env | Unit | P0 |
| ES-03 | Malformed JSON file | Invalid JSON syntax | Fallback to env vars | Config from env + warning | Unit | P1 |
| ES-04 | Empty config file | `{}` in JSON | Load file (empty dict) | Empty dict loaded | Unit | P2 |

**Implementation Notes:**
- Use `monkeypatch` to set environment variables in tests
- Use `tmpdir` to create test config files

##### Method: `send_report(pdf_path: str, subject: str, body: str) -> bool`

| Test ID | Scenario | Setup | Expected Behavior | Assertions | Test Type | Priority |
|---------|----------|-------|-------------------|------------|-----------|----------|
| ES-20 | Valid credentials, valid PDF | Mock SMTP, PDF exists | Email sent, return `True` | `result == True` | Integration | P0 |
| ES-21 | Missing sender_email | Config without sender | Return `False`, error log | `result == False` | Integration | P0 |
| ES-22 | Missing sender_password | Config without password | Return `False`, error log | `result == False` | Integration | P0 |
| ES-23 | Missing recipients | Config without recipients | Return `False`, error log | `result == False` | Integration | P0 |
| ES-24 | PDF file not found | PDF path invalid | Return `False`, error log | `result == False` | Integration | P0 |
| ES-25 | SMTP connection failure | Mock SMTP raises exception | Return `False`, error log | `result == False` | Integration | P1 |
| ES-26 | SMTP auth failure | Mock login() raises | Return `False`, error log | `result == False` | Integration | P1 |
| ES-27 | Default subject line | `subject=None` | Uses auto-generated subject | Subject includes date | Integration | P1 |
| ES-28 | Default body text | `body=None` | Uses default HTML body | Body contains "Automated Report" | Integration | P1 |

**Implementation Notes:**
- **Never send real emails in tests** - use `mock.patch('smtplib.SMTP')` to mock SMTP
- Verify `send_message()` called with correct arguments
- Verify PDF attachment is base64 encoded
- Test HTML body format

---

### 6. End-to-End Integration Tests

#### Function: `generate_report(data_dir: str, output_dir: str, send_email: bool)`

| Test ID | Scenario | Setup | Expected Result | Validation Steps | Test Type | Priority |
|---------|----------|-------|-----------------|------------------|-----------|----------|
| E2E-01 | Complete happy path | All 3 CSVs valid, no email | PDF created successfully | PDF exists, log shows success | Integration | P0 |
| E2E-02 | Happy path with email | All 3 CSVs valid, email=True | PDF + email sent | PDF exists, email sent (mocked) | Integration | P0 |
| E2E-03 | Missing sales_data.csv | Only customer/inventory CSVs | Return `False`, abort | No PDF created, error log | Integration | P0 |
| E2E-04 | Missing customer_data.csv | Only sales/inventory CSVs | PDF created, customer section empty | PDF exists, degraded metrics | Integration | P1 |
| E2E-05 | Missing inventory_data.csv | Only sales/customer CSVs | PDF created, inventory section empty | PDF exists, degraded metrics | Integration | P1 |
| E2E-06 | All CSVs missing | Empty data directory | Return `False`, abort | No PDF, error log | Integration | P0 |
| E2E-07 | Output directory doesn't exist | `output_dir='/new/path'` | Directory created, PDF generated | Directory + PDF exist | Integration | P1 |
| E2E-08 | Invalid sales data schema | sales_data.csv missing 'revenue' | Return `False`, abort | No PDF, error log | Integration | P0 |
| E2E-09 | Chart generation fails | Mock matplotlib to raise exception | PDF created without charts | PDF exists, warning logs | Integration | P2 |
| E2E-10 | Email send fails | Mock SMTP to raise exception | PDF created, email fails, return `True` | PDF exists, email error log | Integration | P1 |

**Validation for E2E Tests:**
1. Check return value (`True` or `False`)
2. Verify PDF file exists and size > 0
3. Verify chart PNG files created
4. Parse log output for expected messages
5. (Optional) Parse PDF content to verify sections present

**Implementation Notes:**
- Use test fixtures to create complete test data directories
- Use `tmpdir` for isolated output directories
- Mock SMTP for email tests
- Capture and parse logs using `caplog`

---

## Manual Testing Checklist

### Visual Quality Checks (PDF Output)

Perform these checks on a generated PDF from sample data:

#### Layout & Formatting
- [ ] **Title page**: Title "Business Operations Report" is centered, blue (#2E86AB), 24pt
- [ ] **Subtitle**: Date/time generation stamp present below title
- [ ] **Executive Summary**: Paragraph text is readable, proper spacing
- [ ] **Section Headers**: All headers are blue, 16pt, left-aligned
- [ ] **Page margins**: 0.75" margins on all sides
- [ ] **No content overflow**: No text or images cut off at page boundaries

#### Tables
- [ ] **Sales Performance table**: Header row is blue with white text, data rows alternate white/gray
- [ ] **Customer Metrics table**: Present if customer_data.csv exists
- [ ] **Inventory Status table**: Present if inventory_data.csv exists
- [ ] **Low Stock Alerts table**: Red header, pink rows, only appears if low stock items exist
- [ ] **Table alignment**: Metric names left-aligned, values right-aligned
- [ ] **Number formatting**: Revenue shows with $ and commas (e.g., "$48,420.00")
- [ ] **Grid lines**: Black grid lines visible around all cells

#### Charts
- [ ] **Revenue by Region chart**: Bar chart present, bars colored blue (#2E86AB)
- [ ] **Revenue by Product chart**: Pie chart present, slices in correct colors (#A23B72, #F18F01, #C73E1D)
- [ ] **Daily Revenue Trend chart**: Line chart present, blue line with markers
- [ ] **Chart labels**: All axis labels, titles, and value labels are readable
- [ ] **Chart sizing**: Charts fit within page width, no excessive whitespace
- [ ] **Chart quality**: No pixelation (should be 300 DPI)

#### Content Accuracy
- [ ] **Date range**: Matches date range in sales_data.csv
- [ ] **Total revenue**: Matches manual sum of revenue column
- [ ] **Region breakdown**: All regions in sales_data.csv represented in chart
- [ ] **Product breakdown**: All products in sales_data.csv represented in chart
- [ ] **Low stock items count**: Matches count of "LOW" status in inventory_data.csv
- [ ] **Low stock details**: Lists correct products, warehouses, and stock levels

### Cross-Platform Testing

Test PDF rendering on multiple viewers:

- [ ] **Adobe Acrobat Reader** (Windows): Charts display correctly, tables formatted properly
- [ ] **Preview.app** (macOS): Charts display correctly, tables formatted properly
- [ ] **Chrome PDF viewer** (browser): Charts display correctly, tables formatted properly
- [ ] **Mobile PDF viewer** (iOS/Android): Readable on small screens, no layout breaks

### Email Testing (if email enabled)

- [ ] **Email received**: Email arrives in inbox (not spam)
- [ ] **Subject line**: Contains "Business Operations Report" and current date
- [ ] **Email body**: HTML formatted, includes generated date/time
- [ ] **PDF attachment**: Present, correct filename with timestamp
- [ ] **PDF attachment size**: ~400-600 KB (reasonable size)
- [ ] **Attachment opens**: PDF opens correctly from email client

### Performance Testing

- [ ] **Small dataset (5 rows)**: Completes in < 3 seconds
- [ ] **Medium dataset (100 rows)**: Completes in < 5 seconds
- [ ] **Large dataset (10,000 rows)**: Completes in < 30 seconds
- [ ] **Memory usage**: Peak memory < 50 MB for typical datasets

### Error Handling Testing

Manually trigger these scenarios and verify graceful behavior:

- [ ] **Delete sales_data.csv mid-run**: Appropriate error message, no crash
- [ ] **Corrupt CSV file**: Clear error message identifying the problem
- [ ] **Invalid email credentials**: Email fails with helpful message, PDF still created
- [ ] **Disk full scenario**: Appropriate error when cannot write PDF
- [ ] **Kill process mid-run**: No corrupted output files left behind (verify cleanup)

---

## Automated Test Implementation Plan

### Test Framework Setup

**Tools:**
- **pytest**: Test runner and framework
- **pytest-cov**: Coverage reporting
- **pytest-mock**: Mocking support
- **freezegun**: Datetime mocking
- **Pillow (PIL)**: Image hash comparison for chart regression testing

**Directory Structure:**
```
portfolio-1-report-generator/
├── report_generator.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py                    # Shared fixtures
│   ├── test_data_validator.py         # DataValidator unit tests
│   ├── test_data_aggregator.py        # DataAggregator unit tests
│   ├── test_chart_generator.py        # ChartGenerator unit tests
│   ├── test_pdf_report_generator.py   # PDFReportGenerator unit tests
│   ├── test_email_sender.py           # EmailSender unit tests
│   ├── test_integration.py            # End-to-end tests
│   └── fixtures/
│       ├── valid_sales_data.csv
│       ├── invalid_sales_data.csv
│       ├── minimal_sales_data.csv
│       └── ...
└── pytest.ini                          # Pytest configuration
```

### Shared Test Fixtures (conftest.py)

```python
import pytest
import pandas as pd
from pathlib import Path

@pytest.fixture
def tmpdir(tmp_path):
    """Temporary directory for test files."""
    return tmp_path

@pytest.fixture
def sample_sales_df():
    """Sample sales DataFrame for testing."""
    return pd.DataFrame({
        'date': pd.to_datetime(['2024-01-01', '2024-01-02', '2024-01-03']),
        'region': ['North', 'South', 'East'],
        'product': ['Widget A', 'Widget B', 'Widget C'],
        'quantity': [10, 20, 30],
        'revenue': [500.0, 1000.0, 1500.0]
    })

@pytest.fixture
def valid_sales_csv(tmpdir, sample_sales_df):
    """Create a valid sales_data.csv file."""
    csv_path = tmpdir / 'sales_data.csv'
    sample_sales_df.to_csv(csv_path, index=False)
    return csv_path

@pytest.fixture
def mock_smtp(mocker):
    """Mock SMTP for email testing."""
    return mocker.patch('smtplib.SMTP')
```

### Example Unit Test (test_data_validator.py)

```python
import pytest
from report_generator import DataValidator

class TestDataValidatorValidateCSV:
    """Test suite for DataValidator.validate_csv_file()"""

    def test_valid_csv_returns_true(self, valid_sales_csv):
        """DV-01: Valid CSV file returns True."""
        validator = DataValidator()
        result = validator.validate_csv_file(str(valid_sales_csv))
        assert result is True

    def test_nonexistent_file_returns_false(self, caplog):
        """DV-02: Nonexistent file returns False and logs error."""
        validator = DataValidator()
        result = validator.validate_csv_file('nonexistent.csv')
        assert result is False
        assert 'File not found' in caplog.text

    def test_non_csv_extension_returns_false(self, tmpdir, caplog):
        """DV-03: File without .csv extension returns False."""
        pdf_file = tmpdir / 'report.pdf'
        pdf_file.write_text('dummy content')

        validator = DataValidator()
        result = validator.validate_csv_file(str(pdf_file))
        assert result is False
        assert 'Not a CSV file' in caplog.text
```

### Example Integration Test (test_integration.py)

```python
import pytest
from pathlib import Path
from report_generator import generate_report

class TestGenerateReportE2E:
    """End-to-end tests for generate_report()"""

    def test_complete_happy_path(self, tmpdir, valid_sales_csv,
                                   valid_customer_csv, valid_inventory_csv):
        """E2E-01: Complete successful report generation."""
        # Setup: Create data directory with all CSVs
        data_dir = tmpdir / 'data'
        data_dir.mkdir()
        # Copy fixtures to data dir...

        output_dir = tmpdir / 'output'

        # Execute
        result = generate_report(str(data_dir), str(output_dir), send_email=False)

        # Assert
        assert result is True
        pdf_files = list(output_dir.glob('business_report_*.pdf'))
        assert len(pdf_files) == 1
        assert pdf_files[0].stat().st_size > 10000  # At least 10 KB

        # Verify charts created
        assert (output_dir / 'revenue_by_region.png').exists()
        assert (output_dir / 'revenue_by_product.png').exists()
        assert (output_dir / 'daily_revenue_trend.png').exists()
```

### Running Tests

**Commands:**
```bash
# Run all tests
pytest tests/

# Run with coverage report
pytest --cov=report_generator --cov-report=html tests/

# Run specific test file
pytest tests/test_data_validator.py

# Run specific test
pytest tests/test_data_validator.py::TestDataValidatorValidateCSV::test_valid_csv_returns_true

# Run tests matching pattern
pytest -k "test_valid"

# Show detailed output
pytest -v

# Show print statements
pytest -s

# Run with coverage and show missing lines
pytest --cov=report_generator --cov-report=term-missing tests/
```

### Coverage Goals

**Minimum coverage targets by module:**
- `DataValidator`: 90% (high criticality, simple logic)
- `DataAggregator`: 85% (core functionality)
- `ChartGenerator`: 70% (visual output, harder to test)
- `PDFReportGenerator`: 75% (ReportLab integration)
- `EmailSender`: 80% (network I/O, use mocks)
- `generate_report`: 90% (main orchestration)

**Overall project coverage target: 80%+**

---

## Continuous Integration (CI) Setup

### GitHub Actions Workflow (.github/workflows/tests.yml)

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v3

    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'

    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install pytest pytest-cov pytest-mock freezegun Pillow

    - name: Run tests with coverage
      run: |
        pytest --cov=report_generator --cov-report=xml --cov-report=term tests/

    - name: Upload coverage to Codecov
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage.xml
        fail_ci_if_error: true
```

### Pre-commit Hooks

Install pre-commit hooks to run tests before commits:

```bash
# .git/hooks/pre-commit
#!/bin/bash
pytest tests/ --cov=report_generator --cov-fail-under=80
```

---

## Test Maintenance Strategy

### When to Update Tests

1. **New feature added**: Write tests BEFORE implementing feature (TDD)
2. **Bug discovered**: Add failing test reproducing bug, then fix
3. **Refactoring code**: Existing tests should still pass (if they don't, tests were too implementation-specific)
4. **Schema changes**: Update test fixtures and expected values
5. **Dependency upgrades**: Re-run full test suite to catch breaking changes

### Test Code Quality Standards

- **DRY principle**: Use fixtures and helper functions to avoid repetition
- **Clear naming**: Test names should describe what they test (e.g., `test_valid_csv_returns_true`)
- **One assertion per test**: Each test should verify one specific behavior
- **Arrange-Act-Assert pattern**: Organize tests into setup, execution, verification sections
- **No test interdependencies**: Tests must run independently and in any order
- **Fast tests**: Unit tests should run in milliseconds; slow tests go in separate integration suite

---

## Regression Test Suite

### Golden Master Testing

For visual outputs (PDFs, charts), maintain "golden master" reference files:

1. **Generate baseline**: Run report generator on fixed sample data, save outputs
2. **Store in repo**: `tests/golden_masters/baseline_report.pdf`, `baseline_chart.png`
3. **Regression test**: Generate new outputs, compare to baselines
4. **Comparison methods**:
   - **PDFs**: Extract text content, compare (ignore timestamps)
   - **Charts**: Image hash comparison (perceptual hash tolerates minor rendering differences)
5. **Update baselines**: When intentional changes made, regenerate and commit new baselines

---

## Performance Benchmarking

### Benchmark Test Suite

Track performance over time to catch regressions:

```python
import pytest
from time import time

def test_report_generation_performance_small_dataset(benchmark):
    """Benchmark: Small dataset (5 rows) should complete in < 3s."""
    def run_report():
        generate_report('tests/fixtures/small_data', '/tmp/output', send_email=False)

    result = benchmark(run_report)
    assert result < 3.0  # seconds

def test_report_generation_performance_large_dataset(benchmark):
    """Benchmark: Large dataset (10k rows) should complete in < 30s."""
    def run_report():
        generate_report('tests/fixtures/large_data', '/tmp/output', send_email=False)

    result = benchmark(run_report)
    assert result < 30.0  # seconds
```

---

## Test Prioritization Matrix

| Priority | Description | Action on Failure | Run Frequency |
|----------|-------------|-------------------|---------------|
| **P0** | Critical path, must never break | Block merge/deployment | Every commit |
| **P1** | Important functionality, graceful degradation OK | Warning, manual review | Every commit |
| **P2** | Edge cases, nice-to-have features | Log issue, fix in next sprint | Daily CI run |
| **P3** | Rare scenarios, documentation value | Log issue, fix when convenient | Weekly full suite |

---

## Summary: Testing Strategy at a Glance

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         TESTING PYRAMID                                  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│                          Manual Testing                                  │
│                     (Visual QA, Cross-platform)                          │
│                              ~ 10 tests                                  │
│                                                                          │
│                   ╱─────────────────────────╲                            │
│                  ╱   E2E Integration Tests   ╲                           │
│                 ╱    (End-to-end scenarios)   ╲                          │
│                ╱         ~ 20 tests            ╲                         │
│               ╱───────────────────────────────── ╲                       │
│              ╱    Module Integration Tests       ╲                       │
│             ╱   (Aggregator, Charts, PDF, Email)  ╲                      │
│            ╱            ~ 50 tests                 ╲                     │
│           ╱─────────────────────────────────────────╲                    │
│          ╱              Unit Tests                   ╲                   │
│         ╱    (Validator, individual methods)          ╲                  │
│        ╱               ~ 80 tests                      ╲                 │
│       ╱─────────────────────────────────────────────────╲               │
│                                                                          │
│  Total: ~160 automated tests + ~40 manual checks                        │
│  Coverage target: 80%+                                                   │
│  Execution time: < 2 minutes (automated suite)                          │
└─────────────────────────────────────────────────────────────────────────┘
```

**Key Principles:**
1. **Many fast unit tests** at the base (80 tests, run in seconds)
2. **Fewer integration tests** in the middle (70 tests, run in 1-2 minutes)
3. **Minimal manual tests** at the top (40 checks, run weekly or before release)

---

**END OF TESTING STRATEGY DOCUMENT**
