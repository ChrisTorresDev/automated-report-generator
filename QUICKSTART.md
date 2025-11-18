# Quick Start Guide - Automated Report Generator

## 5-Minute Demo

### Step 1: Install Dependencies (30 seconds)

```bash
cd portfolio-1-report-generator
pip3 install -r requirements.txt
```

### Step 2: Run with Sample Data (10 seconds)

```bash
python3 report_generator.py
```

You'll see:
```
============================================================
AUTOMATED REPORT GENERATION STARTED
============================================================
Step 1: Aggregating data from CSV files...
Successfully loaded sales_data.csv: 20 rows, 5 columns
Successfully loaded customer_data.csv: 5 rows, 4 columns
Successfully loaded inventory_data.csv: 12 rows, 5 columns
Step 2: Generating charts...
Created chart: output/revenue_by_region.png
Created chart: output/revenue_by_product.png
Created chart: output/daily_trend.png
Step 3: Generating PDF report...
PDF report generated: output/business_report_TIMESTAMP.pdf
============================================================
REPORT GENERATION COMPLETED SUCCESSFULLY
============================================================
```

### Step 3: View Your Report (30 seconds)

```bash
open output/business_report_*.pdf
```

Or on Linux:
```bash
xdg-open output/business_report_*.pdf
```

### Step 4: Check the Charts (30 seconds)

```bash
ls -lh output/
```

You'll see:
- `business_report_TIMESTAMP.pdf` - Complete professional report
- `revenue_by_region.png` - Bar chart
- `revenue_by_product.png` - Pie chart
- `daily_trend.png` - Line chart trend

---

## Using with Your Own Data

### Step 1: Prepare Your CSV Files

Create three CSV files in a directory:

**sales_data.csv**:
```csv
date,region,product,quantity,revenue
2024-01-01,North,Widget A,45,2250.00
```

**customer_data.csv**:
```csv
date,new_customers,returning_customers,total_orders
2024-01-01,12,45,156
```

**inventory_data.csv**:
```csv
product,warehouse,stock_level,reorder_point,status
Widget A,North Warehouse,245,100,OK
```

### Step 2: Run with Your Data

```bash
python3 report_generator.py --data-dir /path/to/your/csv/files
```

---

## Email Setup (Optional)

### Option 1: Configuration File

```bash
cp email_config.json.template email_config.json
```

Edit `email_config.json`:
```json
{
  "smtp_server": "smtp.gmail.com",
  "smtp_port": 587,
  "sender_email": "your-email@gmail.com",
  "sender_password": "your-app-password",
  "recipient_emails": ["recipient@example.com"]
}
```

### Option 2: Environment Variables

```bash
export SMTP_SERVER="smtp.gmail.com"
export SMTP_PORT="587"
export SENDER_EMAIL="your-email@gmail.com"
export SENDER_PASSWORD="your-app-password"
export RECIPIENT_EMAILS="recipient1@example.com,recipient2@example.com"
```

### Send Report via Email

```bash
python3 report_generator.py --email
```

---

## Common Use Cases

### Weekly Report (Monday 9 AM)

**Linux/Mac (cron)**:
```bash
crontab -e
# Add this line:
0 9 * * 1 cd /path/to/portfolio-1-report-generator && python3 report_generator.py --email
```

**Windows (Task Scheduler)**:
1. Open Task Scheduler
2. Create Basic Task → "Weekly Report"
3. Trigger: Weekly, Monday, 9:00 AM
4. Action: Start a program
   - Program: `python3`
   - Arguments: `report_generator.py --email`
   - Start in: `C:\path\to\portfolio-1-report-generator`

### Custom Output Location

```bash
python3 report_generator.py --output-dir ~/Documents/Reports
```

### Verbose Logging (for debugging)

```bash
python3 report_generator.py --verbose
```

Check logs:
```bash
cat report_generator.log
```

---

## Troubleshooting

### "Module not found" error
```bash
pip3 install -r requirements.txt
```

### "File not found" error
Check that your data directory has the required CSV files:
```bash
ls sample_data/
# Should show: sales_data.csv, customer_data.csv, inventory_data.csv
```

### Email not sending
1. For Gmail, use App Password (not regular password)
2. Enable 2-Factor Authentication first
3. Generate App Password at: https://myaccount.google.com/apppasswords

### Charts not appearing
Check the log file:
```bash
cat report_generator.log
```

---

## What the Tool Does

1. **Reads CSV Files**: Loads data from multiple sources
2. **Validates Data**: Checks for missing columns, empty data, format issues
3. **Calculates Metrics**: Automatically computes totals, averages, trends
4. **Generates Charts**: Creates professional bar, pie, and line charts
5. **Formats PDF**: Produces polished report with tables and visualizations
6. **Sends Email**: Delivers report to stakeholders (optional)

**Time**: 5-10 seconds for typical datasets
**Output**: Professional PDF report + individual chart images

---

## Next Steps

1. Run the demo with sample data
2. Review the generated PDF to see the output format
3. Prepare your own CSV files following the format
4. Run with your data
5. Customize as needed (see README.md for details)

---

## Testing (Optional)

The project includes 29 automated tests with 73% code coverage:

```bash
# Install testing dependencies
pip install pytest pytest-cov

# Run all tests (takes <2 seconds)
pytest tests/

# Run with coverage report
pytest --cov=report_generator tests/
```

**Test Coverage:**
- ✅ Data validation and cleaning
- ✅ CSV file loading and aggregation
- ✅ Chart generation with visual regression testing
- ✅ End-to-end report generation

See `README.md` Testing section for details.

---

## Support

- See `README.md` for detailed documentation
- See `PORTFOLIO.md` for Upwork portfolio guidance
- Check `report_generator.log` for execution details
- Review sample data files for expected format

---

**That's it!** You now have a working automated report generator with comprehensive tests.
