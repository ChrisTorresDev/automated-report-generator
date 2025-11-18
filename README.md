# Automated Report Generator

## Problem → Solution → Result

### The Problem

Operations teams across industries face a recurring challenge: manually compiling data from multiple sources into weekly or monthly reports. This process typically involves:

- Opening 3-5 different CSV exports from various systems
- Copying and pasting data into Excel spreadsheets
- Creating charts and visualizations manually
- Formatting everything into a presentable document
- Emailing the report to stakeholders

**Time Cost**: 2-3 hours per week
**Error Rate**: High (manual data entry and calculations)
**Scalability**: Limited (doesn't scale as data volume grows)

### The Solution

This automated Python tool completely eliminates manual report compilation. It:

1. **Aggregates Data**: Automatically reads and combines data from multiple CSV sources
2. **Validates Quality**: Checks data integrity with comprehensive error reporting
3. **Generates Insights**: Calculates key metrics and trends automatically
4. **Creates Visualizations**: Produces professional charts (bar, pie, line graphs)
5. **Formats PDF**: Generates a polished, branded PDF report
6. **Delivers Automatically**: Emails the report to stakeholders with one command

**Technical Stack**: Python, pandas, matplotlib, ReportLab, smtplib

### The Result

- Weekly reporting reduced from **2.5 hours to 5 minutes** (one-click execution)
- **Zero manual data entry errors**
- **Consistent formatting** across all reports
- **Scalable solution** that handles growing data volumes
- **Schedule-ready** (can run via cron/Task Scheduler for complete automation)

---

## Features

- **Multi-Source Data Aggregation**: Combines data from multiple CSV files
- **Data Validation**: Comprehensive checks for missing data, invalid formats, and integrity issues
- **Professional PDF Reports**: Multi-page reports with tables, charts, and formatted sections
- **Visual Analytics**: Automatic generation of bar charts, pie charts, and trend lines
- **Email Automation**: One-command delivery to multiple stakeholders
- **Error Handling**: Robust error reporting and logging
- **CLI Interface**: Easy-to-use command-line interface with helpful options
- **Configuration**: JSON-based or environment variable configuration
- **Extensible Design**: Clean, modular code for easy customization

---

## Installation

### Prerequisites

- Python 3.7 or higher
- pip package manager

### Setup Steps

1. **Clone or download this repository**

```bash
cd portfolio-1-report-generator
```

2. **Install required dependencies**

```bash
pip3 install -r requirements.txt
```

3. **Configure email settings (optional, for email functionality)**

Option A - Using configuration file:
```bash
cp email_config.json.template email_config.json
# Edit email_config.json with your email settings
```

Option B - Using environment variables:
```bash
export SMTP_SERVER="smtp.gmail.com"
export SMTP_PORT="587"
export SENDER_EMAIL="your-email@gmail.com"
export SENDER_PASSWORD="your-app-password"
export RECIPIENT_EMAILS="recipient1@example.com,recipient2@example.com"
```

**Note for Gmail users**: You'll need to use an [App Password](https://support.google.com/accounts/answer/185833) instead of your regular Gmail password.

---

## Usage

### Basic Usage (Demo with Sample Data)

Generate a report using the included sample data:

```bash
python3 report_generator.py
```

This will:
- Read data from `sample_data/*.csv` files
- Generate charts in `output/` directory
- Create a PDF report in `output/business_report_TIMESTAMP.pdf`

### Generate Report and Send via Email

```bash
python3 report_generator.py --email
```

### Use Your Own Data

```bash
python3 report_generator.py --data-dir /path/to/your/csv/files --output-dir /path/to/output
```

### All Options

```bash
python3 report_generator.py --help
```

**Available Options**:
- `--data-dir`: Directory containing CSV data files (default: sample_data)
- `--output-dir`: Directory for output files (default: output)
- `--email`: Send report via email after generation
- `--verbose`: Enable verbose logging

---

## Expected CSV File Format

The tool expects three CSV files in your data directory:

### 1. sales_data.csv

Required columns:
- `date`: Date in YYYY-MM-DD format
- `region`: Geographic region (e.g., North, South, East, West)
- `product`: Product name
- `quantity`: Number of units sold
- `revenue`: Revenue amount

Example:
```csv
date,region,product,quantity,revenue
2024-01-01,North,Widget A,45,2250.00
2024-01-01,South,Widget B,32,1920.00
```

### 2. customer_data.csv

Required columns:
- `date`: Date in YYYY-MM-DD format
- `new_customers`: Number of new customers
- `returning_customers`: Number of returning customers
- `total_orders`: Total number of orders

Example:
```csv
date,new_customers,returning_customers,total_orders
2024-01-01,12,45,156
2024-01-02,15,52,167
```

### 3. inventory_data.csv

Required columns:
- `product`: Product name
- `warehouse`: Warehouse location
- `stock_level`: Current stock quantity
- `reorder_point`: Minimum stock level before reorder
- `status`: Status indicator (OK, LOW, etc.)

Example:
```csv
product,warehouse,stock_level,reorder_point,status
Widget A,North Warehouse,245,100,OK
Widget A,South Warehouse,89,100,LOW
```

---

## Output Examples

### Generated Files

After running the tool, you'll find in the output directory:

1. **business_report_YYYYMMDD_HHMMSS.pdf** - Main report document
2. **revenue_by_region.png** - Bar chart of revenue by region
3. **revenue_by_product.png** - Pie chart of revenue distribution
4. **daily_trend.png** - Line chart showing daily revenue trends

### Sample Report Contents

The PDF report includes:

1. **Title Page**: Report title, generation date/time
2. **Executive Summary**: High-level overview of key findings
3. **Sales Performance**:
   - Total revenue
   - Average daily revenue
   - Total quantity sold
   - Reporting period
4. **Visual Analytics**:
   - Revenue by region (bar chart)
   - Revenue distribution by product (pie chart)
   - Daily revenue trend (line chart)
5. **Customer Metrics**:
   - Total new customers
   - Total returning customers
   - Total orders
   - Average daily orders
6. **Inventory Status**:
   - Total stock units
   - Low stock items count
7. **Alerts Section**:
   - Low stock warnings with specific details

---

## Customization

### Adding New Data Sources

To add a new CSV data source:

1. Create a new aggregation method in the `DataAggregator` class:

```python
def aggregate_your_data(self) -> Dict:
    df = self.load_csv('your_data.csv', required_columns=['col1', 'col2'])
    if df is None:
        return {}

    metrics = {
        'your_metric': df['column'].sum(),
        # Add your calculations
    }

    return metrics
```

2. Call your method in the `generate_report()` function
3. Add the metrics to the PDF report

### Customizing Report Appearance

Modify the `PDFReportGenerator` class to change:
- Colors (update HexColor values)
- Fonts (change font names and sizes)
- Layout (adjust margins, spacing)
- Branding (add logos, custom headers)

### Scheduling Automatic Reports

**Linux/Mac (cron)**:
```bash
# Edit crontab
crontab -e

# Add line to run every Monday at 9 AM
0 9 * * 1 cd /path/to/report_generator && python3 report_generator.py --email
```

**Windows (Task Scheduler)**:
1. Open Task Scheduler
2. Create Basic Task
3. Set trigger (e.g., weekly on Monday at 9 AM)
4. Set action: Run `python3 report_generator.py --email`
5. Set start in: Your project directory

---

## Email Configuration

### Gmail Setup

1. Enable 2-Factor Authentication on your Google account
2. Generate an App Password:
   - Go to Google Account → Security → 2-Step Verification → App passwords
   - Create password for "Mail" on "Other device"
   - Use this password in your configuration

### Configuration File (email_config.json)

```json
{
  "smtp_server": "smtp.gmail.com",
  "smtp_port": 587,
  "sender_email": "your-email@gmail.com",
  "sender_password": "your-app-password",
  "recipient_emails": [
    "recipient1@example.com",
    "recipient2@example.com"
  ]
}
```

**Security Note**: Never commit `email_config.json` to version control if it contains real credentials. The template file is provided for reference.

### Other Email Providers

**Outlook/Office 365**:
- SMTP Server: `smtp.office365.com`
- Port: `587`

**Yahoo Mail**:
- SMTP Server: `smtp.mail.yahoo.com`
- Port: `587`

---

## Error Handling

The tool includes comprehensive error handling:

### Data Validation Errors
- Missing CSV files → Clear error message with file path
- Invalid CSV format → Reports parsing errors
- Missing required columns → Lists which columns are missing
- Empty datasets → Warns and continues with available data

### Email Errors
- Authentication failures → Suggests checking credentials
- Connection issues → Reports SMTP server problems
- Missing configuration → Guides user to setup steps

### All errors are logged to `report_generator.log`

---

## Project Structure

```
portfolio-1-report-generator/
├── report_generator.py          # Main application
├── sample_data/                 # Sample CSV files for demo
│   ├── sales_data.csv
│   ├── customer_data.csv
│   └── inventory_data.csv
├── output/                      # Generated reports and charts
│   ├── business_report_*.pdf
│   ├── revenue_by_region.png
│   ├── revenue_by_product.png
│   └── daily_trend.png
├── tests/                       # Test suite (29 tests, 73% coverage)
│   ├── conftest.py              # Shared test fixtures
│   ├── test_data_validator.py  # Validator unit tests
│   ├── test_data_aggregator.py # Aggregator tests
│   ├── test_chart_regression.py # Chart regression tests
│   └── test_integration.py     # End-to-end tests
├── requirements.txt             # Python dependencies
├── email_config.json.template   # Email configuration template
├── report_generator.log         # Application logs
└── README.md                    # This file
```

---

## Testing

The project includes a comprehensive test suite to ensure reliability and catch regressions.

### Running Tests

```bash
# Install testing dependencies
pip install pytest pytest-cov

# Run all tests
pytest tests/

# Run with coverage report
pytest --cov=report_generator --cov-report=html tests/

# Run specific test file
pytest tests/test_data_validator.py

# Run tests in verbose mode
pytest -v tests/
```

### Test Coverage

**Current Coverage: 73%** (29 tests passing in <2 seconds)

- ✅ **DataValidator**: 16 unit tests covering file validation, DataFrame validation, data cleaning, and new helper methods
- ✅ **DataAggregator**: 6 tests covering CSV loading, sales/customer/inventory aggregation, and error handling
- ✅ **Chart Regression**: 5 tests using image hashing to detect visual changes in generated charts
- ✅ **Integration**: 2 end-to-end tests for complete report generation workflow

### Chart Regression Testing

The test suite includes visual regression testing for charts:

```bash
# Chart regression tests create baseline hashes on first run
pytest tests/test_chart_regression.py

# Subsequent runs compare against baselines to detect changes
# If charts intentionally change, reset baselines:
rm tests/fixtures/chart_baselines/*_hash.txt
```

### Validator Helper Methods

New validator methods added for robust data validation:

```python
from report_generator import DataValidator
import pandas as pd

df = pd.DataFrame({'revenue': [100, 200, 300]})

# Validate numeric columns
is_valid, msg = DataValidator.validate_numeric_column(df, 'revenue')

# Validate date columns
is_valid, msg = DataValidator.validate_date_column(df, 'date')

# Validate categorical columns (with case-insensitive option)
is_valid, msg = DataValidator.validate_categorical_column(
    df, 'status', expected_values=['OK', 'LOW'], case_sensitive=False
)

# Normalize categorical values (lowercase/uppercase/title)
df = DataValidator.normalize_categorical_column(df, 'region', method='lower')

# Validate numeric range
is_valid, msg = DataValidator.validate_column_range(df, 'stock', min_value=0, max_value=1000)
```

---

## Dependencies

- **pandas**: Data manipulation and analysis
- **matplotlib**: Chart generation
- **reportlab**: PDF generation
- **smtplib**: Email sending (Python standard library)

See `requirements.txt` for specific versions.

---

## Technical Highlights

### Code Quality
- **Modular Design**: Separate classes for validation, aggregation, charting, PDF, and email
- **Type Hints**: Full type annotations for better code clarity
- **Error Handling**: Try-except blocks with informative logging
- **Logging**: Comprehensive logging to file and console
- **Documentation**: Docstrings for all classes and methods

### Best Practices
- **No Hardcoded Credentials**: Uses configuration files or environment variables
- **Input Validation**: Validates all data before processing
- **Graceful Degradation**: Continues processing if non-critical data is missing
- **Clean Code**: PEP 8 compliant, readable, well-structured

### Security Considerations
- Email credentials stored in separate config file (not in code)
- Config file template provided (actual credentials never committed)
- SMTP with TLS encryption for secure email transmission

---

## Use Cases

This tool is perfect for:

- **Weekly/Monthly Business Reports**: Automated KPI tracking and distribution
- **Operations Teams**: Inventory management and supply chain reporting
- **Sales Teams**: Revenue analysis and performance tracking
- **Management Dashboards**: Executive summaries from operational data
- **Data Analytics**: Automated insights from multiple data sources

---

## Troubleshooting

### "Module not found" errors
```bash
pip3 install -r requirements.txt
```

### Email not sending (Gmail)
- Ensure 2-Factor Authentication is enabled
- Use App Password, not regular password
- Check that "Less secure app access" is not blocking it

### Charts not appearing in PDF
- Check that output directory is writable
- Verify matplotlib is installed correctly
- Look for errors in `report_generator.log`

### CSV file not found
- Verify file paths are correct
- Check that CSV files are in the specified data directory
- Use `--verbose` flag to see detailed file operations

---

## Future Enhancements

Potential additions for client-specific needs:

- Database connectivity (PostgreSQL, MySQL, MongoDB)
- Google Sheets integration
- Interactive HTML reports
- Dashboard web interface
- Slack/Teams notifications
- Custom chart types (scatter, heatmaps, etc.)
- Multi-language support
- Report templates library

---

## License

MIT License - Free to use and modify for personal or commercial projects.

---

## Support

For questions or customization requests, please contact me through my Upwork profile.

---

## Author

Built by [Your Name] as part of a Python automation portfolio demonstrating:
- Data processing and validation
- PDF report generation
- Email automation
- Professional code quality
- Clear business value delivery

**Contact**: [Your Upwork Profile URL]

---

## Demonstration

To see this tool in action:

1. Run the demo: `python3 report_generator.py`
2. Check the `output/` directory for generated PDF and charts
3. Review the PDF to see the complete report format
4. Check `report_generator.log` for execution details

**Estimated first run time**: 5-10 seconds (depending on data volume)

---

*This tool demonstrates how automation can transform time-consuming manual processes into efficient, error-free, one-click operations.*
