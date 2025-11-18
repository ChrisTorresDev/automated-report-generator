# CLI Enhancement Plan & Argparse Roadmap
**Generated:** November 17, 2025
**Purpose:** Outline comprehensive CLI improvements for better user experience and configurability

---

## Current CLI State (Baseline)

### Existing Arguments
```bash
python report_generator.py [--data-dir DIR] [--output-dir DIR] [--email] [--verbose]
```

**Current flags:**
- `--data-dir`: Input CSV directory (default: `sample_data`)
- `--output-dir`: Output directory for PDF/charts (default: `output`)
- `--email`: Boolean flag to send email
- `--verbose`: Enable debug logging

**Strengths:**
- ✅ Simple, clean interface
- ✅ Sensible defaults for quick start
- ✅ Help text with examples

**Limitations:**
- ❌ No way to configure specific CSV filenames (hardcoded)
- ❌ No control over which sections to include in report
- ❌ No format options (PDF only, no HTML/Excel/JSON)
- ❌ Email config requires external file, not CLI-configurable
- ❌ No dry-run or validation-only mode
- ❌ No way to specify report title or branding
- ❌ Limited error messages for invalid inputs
- ❌ No progress indicators for long-running operations
- ❌ No config file support for repeatable runs

---

## Enhancement Roadmap: 3 Phases

### Phase 1: Essential Improvements (MVP++)
**Timeline:** Week of Nov 17-21
**Goal:** Fix critical UX gaps without breaking existing usage

#### 1.1 Input Validation & Error Messages

**Problem:** Users get cryptic pandas/Python errors when inputs are wrong

**Enhancement:**
```python
# Add --validate flag for pre-flight checks
parser.add_argument(
    '--validate',
    action='store_true',
    help='Validate CSV files without generating report (dry-run mode)'
)
```

**Behavior:**
```bash
$ python report_generator.py --validate

✓ Checking data directory: sample_data/
✓ Found sales_data.csv (21 rows, 5 columns)
✓ Found customer_data.csv (6 rows, 4 columns)
✓ Found inventory_data.csv (14 rows, 5 columns)

Schema Validation:
✓ sales_data.csv: Required columns present (date, revenue)
✓ sales_data.csv: Date column parseable (2024-01-01 to 2024-01-05)
✓ sales_data.csv: Revenue values numeric (sum: $48,420.00)
⚠ customer_data.csv: Optional column 'date' missing - metrics will be limited
✓ inventory_data.csv: Status column values valid (OK, LOW)

Summary: Ready to generate report ✓
```

**Implementation:**
- Add `validate_inputs()` function that runs all validators without generating output
- Return detailed results with color-coded output (green ✓, yellow ⚠, red ✗)
- Exit code: 0 if valid, 1 if errors found

#### 1.2 Progress Indicators

**Problem:** Long-running operations show no feedback (appears frozen)

**Enhancement:**
```python
# Add --quiet flag (opposite of verbose)
parser.add_argument(
    '--quiet',
    action='store_true',
    help='Suppress progress output (errors only)'
)
```

**Behavior:**
```bash
$ python report_generator.py

Automated Report Generator v1.0
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[1/4] Loading CSV files...           ✓ (0.1s)
[2/4] Generating charts...           ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿ (0.8s)
[3/4] Building PDF report...         ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿ (0.5s)
[4/4] Saving output...               ✓ (0.1s)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Report generated successfully!
  Location: output/business_report_20251117_143022.pdf
  Size: 487 KB
  Pages: 3
  Processing time: 2.5s
```

**Implementation:**
- Use `rich` library for progress bars and formatted output
- Track time for each major step
- Show spinner during chart generation (slowest step)
- Respect `--quiet` flag to suppress all progress (errors only)

#### 1.3 Flexible CSV Filenames

**Problem:** Hardcoded filenames (`sales_data.csv`, etc.) prevent using custom files

**Enhancement:**
```python
parser.add_argument(
    '--sales-file',
    default='sales_data.csv',
    help='Sales data CSV filename (default: sales_data.csv)'
)

parser.add_argument(
    '--customer-file',
    default='customer_data.csv',
    help='Customer data CSV filename (default: customer_data.csv)'
)

parser.add_argument(
    '--inventory-file',
    default='inventory_data.csv',
    help='Inventory data CSV filename (default: inventory_data.csv)'
)
```

**Usage:**
```bash
# Use custom filenames
python report_generator.py --sales-file my_sales.csv --customer-file my_customers.csv

# Mix default and custom
python report_generator.py --sales-file q4_sales.csv
```

**Implementation:**
- Pass filenames to `DataAggregator` constructor
- Update `aggregate_*_data()` methods to use configurable filenames
- Backward compatible: defaults match current hardcoded names

#### 1.4 Report Customization (Title & Date Range)

**Problem:** Report title is generic, no way to specify reporting period

**Enhancement:**
```python
parser.add_argument(
    '--title',
    default='Business Operations Report',
    help='Report title (default: Business Operations Report)'
)

parser.add_argument(
    '--subtitle',
    default=None,
    help='Report subtitle (default: auto-generated timestamp)'
)

parser.add_argument(
    '--date-range',
    default=None,
    help='Custom date range text for report (e.g., "Q4 2024")'
)
```

**Usage:**
```bash
python report_generator.py --title "Q4 2024 Sales Review" --subtitle "For Executive Team"
```

**Implementation:**
- Pass title/subtitle to `PDFReportGenerator.add_title()`
- Override auto-generated subtitle if provided
- Display custom date range in executive summary if provided

---

### Phase 2: Power User Features
**Timeline:** Week of Nov 24-28
**Goal:** Add advanced control for customization and automation

#### 2.1 Section Control (Modular Reports)

**Problem:** No way to exclude sections (e.g., skip inventory if not relevant)

**Enhancement:**
```python
parser.add_argument(
    '--include-sections',
    nargs='+',
    choices=['sales', 'customers', 'inventory', 'charts', 'alerts'],
    default=['sales', 'customers', 'inventory', 'charts', 'alerts'],
    help='Report sections to include (default: all)'
)

parser.add_argument(
    '--exclude-sections',
    nargs='+',
    choices=['sales', 'customers', 'inventory', 'charts', 'alerts'],
    default=[],
    help='Report sections to exclude'
)
```

**Usage:**
```bash
# Sales-only report (no customer or inventory data)
python report_generator.py --include-sections sales charts

# Exclude low stock alerts
python report_generator.py --exclude-sections alerts

# Metrics only, no charts
python report_generator.py --exclude-sections charts
```

**Implementation:**
- Add section flags to `generate_report()` function
- Conditional logic to skip aggregation/PDF sections
- Update tests to cover section combinations

#### 2.2 Output Format Options

**Problem:** PDF-only output; users might want HTML for web display or JSON for APIs

**Enhancement:**
```python
parser.add_argument(
    '--format',
    choices=['pdf', 'html', 'json', 'excel'],
    default='pdf',
    help='Output format (default: pdf)'
)

parser.add_argument(
    '--formats',
    nargs='+',
    choices=['pdf', 'html', 'json', 'excel'],
    default=None,
    help='Generate multiple formats (e.g., --formats pdf html json)'
)
```

**Usage:**
```bash
# Single format
python report_generator.py --format html

# Multiple formats
python report_generator.py --formats pdf html json
```

**Output Examples:**
- **PDF**: `business_report_20251117.pdf` (current behavior)
- **HTML**: `business_report_20251117.html` (styled webpage, embeds charts as base64 images)
- **JSON**: `business_report_20251117.json` (structured data, no formatting)
- **Excel**: `business_report_20251117.xlsx` (metrics in sheets, charts embedded)

**Implementation:**
- Create `HTMLReportGenerator`, `JSONReportGenerator`, `ExcelReportGenerator` classes
- Share chart generation logic across formats
- JSON format outputs raw metrics dictionaries for API consumption

#### 2.3 Email Configuration via CLI

**Problem:** Email config requires editing JSON file; inconvenient for CI/CD

**Enhancement:**
```python
parser.add_argument(
    '--email-to',
    nargs='+',
    help='Recipient email addresses (space-separated)'
)

parser.add_argument(
    '--email-from',
    help='Sender email address'
)

parser.add_argument(
    '--email-subject',
    help='Email subject line (default: auto-generated)'
)

parser.add_argument(
    '--smtp-server',
    help='SMTP server hostname (default: smtp.gmail.com)'
)

parser.add_argument(
    '--smtp-port',
    type=int,
    help='SMTP server port (default: 587)'
)
```

**Usage:**
```bash
# Email with CLI config (no email_config.json needed)
python report_generator.py --email \
    --email-to john@example.com jane@example.com \
    --email-from reports@company.com \
    --email-subject "Q4 Report" \
    --smtp-server smtp.office365.com

# Password via environment variable (security best practice)
export SMTP_PASSWORD=mypassword
python report_generator.py --email --email-to john@example.com --email-from reports@company.com
```

**Implementation:**
- CLI args override email_config.json values
- Priority: CLI args > env vars > config file > defaults
- Validate email addresses (basic regex check)
- Error if `--email` flag set but no recipients configured

#### 2.4 Config File Support

**Problem:** Complex CLI commands are tedious to repeat

**Enhancement:**
```python
parser.add_argument(
    '--config',
    help='Load configuration from YAML/JSON file'
)

parser.add_argument(
    '--save-config',
    help='Save current arguments to config file for reuse'
)
```

**Config File Format (YAML):**
```yaml
# report_config.yaml
data_dir: /data/q4_2024
output_dir: /reports/q4
title: "Q4 2024 Sales Review"
subtitle: "Executive Summary"
email: true
email_to:
  - john@example.com
  - jane@example.com
email_from: reports@company.com
include_sections:
  - sales
  - customers
  - charts
format: pdf
```

**Usage:**
```bash
# Load config file
python report_generator.py --config report_config.yaml

# Save current args to config
python report_generator.py --data-dir /data/q4 --title "Q4 Report" --save-config q4_config.yaml

# CLI args override config file
python report_generator.py --config base_config.yaml --title "Custom Title"
```

**Implementation:**
- Use `PyYAML` or `pyyaml-include` for YAML support
- JSON config also supported (auto-detect by extension)
- `--save-config` serializes argparse namespace to YAML
- CLI args take precedence over config file values

#### 2.5 Chart Customization

**Problem:** Hardcoded chart colors and styles don't match corporate branding

**Enhancement:**
```python
parser.add_argument(
    '--chart-style',
    choices=['default', 'minimal', 'dark', 'corporate'],
    default='default',
    help='Chart visual style (default: default)'
)

parser.add_argument(
    '--chart-colors',
    nargs='+',
    help='Custom chart color palette (hex codes, e.g., #FF5733 #33FF57)'
)

parser.add_argument(
    '--no-charts',
    action='store_true',
    help='Skip chart generation (faster processing)'
)
```

**Usage:**
```bash
# Corporate branding colors
python report_generator.py --chart-colors #003366 #FF6600 #00CC99

# Dark mode charts
python report_generator.py --chart-style dark

# Skip charts entirely (fastest)
python report_generator.py --no-charts
```

**Implementation:**
- Define style presets in `ChartGenerator` class
- `--chart-colors` overrides default palette
- `--no-charts` equivalent to `--exclude-sections charts`

---

### Phase 3: Advanced Automation & Integration
**Timeline:** Week of Dec 1-5
**Goal:** Enable CI/CD integration, scheduling, and advanced workflows

#### 3.1 Scheduling & Automation Support

**Problem:** No built-in scheduling; users must setup cron manually

**Enhancement:**
```python
parser.add_argument(
    '--schedule',
    help='Schedule report generation (cron syntax or "daily", "weekly", "monthly")'
)

parser.add_argument(
    '--daemon',
    action='store_true',
    help='Run as background daemon for scheduled reports'
)
```

**Usage:**
```bash
# Run daily at 8am
python report_generator.py --schedule daily --daemon

# Custom cron schedule (every Monday at 9am)
python report_generator.py --schedule "0 9 * * 1" --daemon

# One-time scheduled run (run once at specific time)
python report_generator.py --schedule "2024-11-18 14:00"
```

**Implementation:**
- Use `schedule` library for simple scheduling
- Use `apscheduler` for advanced cron syntax
- `--daemon` forks process and runs in background
- Logs to file instead of stdout when daemonized
- Create PID file to prevent duplicate daemons

#### 3.2 Webhook & Notification Integration

**Problem:** Limited notification options (email only)

**Enhancement:**
```python
parser.add_argument(
    '--webhook',
    nargs='+',
    help='Webhook URLs to POST report metadata (Slack, Discord, custom)'
)

parser.add_argument(
    '--slack-webhook',
    help='Slack webhook URL for notifications'
)

parser.add_argument(
    '--discord-webhook',
    help='Discord webhook URL for notifications'
)
```

**Usage:**
```bash
# Slack notification
python report_generator.py --slack-webhook https://hooks.slack.com/services/YOUR/WEBHOOK/URL

# Multiple webhooks
python report_generator.py \
    --webhook https://api.company.com/reports \
    --slack-webhook https://hooks.slack.com/...

# Notification only (no email)
python report_generator.py --slack-webhook URL --no-email
```

**Webhook Payload (JSON):**
```json
{
  "report_title": "Business Operations Report",
  "date_generated": "2025-11-17T14:30:22Z",
  "date_range": "2024-01-01 to 2024-01-05",
  "metrics": {
    "total_revenue": 48420.00,
    "total_orders": 841,
    "low_stock_items": 3
  },
  "file_url": "https://reports.company.com/business_report_20251117.pdf"
}
```

**Implementation:**
- Use `requests` library to POST to webhooks
- Special formatting for Slack/Discord (rich message cards)
- Retry logic with exponential backoff (3 attempts)
- Continue even if webhook fails (non-blocking)

#### 3.3 Data Source Connectors

**Problem:** Manual CSV upload required; no direct database/API integration

**Enhancement:**
```python
parser.add_argument(
    '--source',
    choices=['csv', 'database', 'api', 'google-sheets'],
    default='csv',
    help='Data source type (default: csv)'
)

parser.add_argument(
    '--db-connection',
    help='Database connection string (e.g., postgresql://user:pass@host/db)'
)

parser.add_argument(
    '--api-endpoint',
    help='API endpoint URL for data fetching'
)

parser.add_argument(
    '--google-sheet-id',
    help='Google Sheets document ID'
)
```

**Usage:**
```bash
# PostgreSQL database
python report_generator.py --source database \
    --db-connection "postgresql://user:pass@localhost/sales_db"

# REST API
python report_generator.py --source api \
    --api-endpoint "https://api.company.com/v1/sales-data"

# Google Sheets
python report_generator.py --source google-sheets \
    --google-sheet-id "1BxiMVs0XRA5nFMdKvBdBZjgmUUqptlbs74OgvE2upms"
```

**Implementation:**
- Create `DataSourceAdapter` interface with `fetch_sales()`, `fetch_customers()`, etc.
- Implement adapters: `CSVAdapter`, `DatabaseAdapter`, `APIAdapter`, `GoogleSheetsAdapter`
- Database adapter uses SQLAlchemy for multi-DB support
- API adapter handles auth (API keys, OAuth)
- Google Sheets adapter uses `gspread` library

#### 3.4 Diff Mode (Compare Reports)

**Problem:** No way to compare current data against previous period

**Enhancement:**
```python
parser.add_argument(
    '--compare',
    help='Compare against previous report (provide previous CSV directory or report JSON)'
)

parser.add_argument(
    '--show-changes',
    action='store_true',
    help='Highlight changes from previous period'
)
```

**Usage:**
```bash
# Compare this month vs last month
python report_generator.py \
    --data-dir data/2024-11 \
    --compare data/2024-10 \
    --show-changes
```

**Report Output with Comparison:**
```
Sales Performance
┌─────────────────────┬──────────────┬──────────────┬─────────┐
│ Metric              │ Current      │ Previous     │ Change  │
├─────────────────────┼──────────────┼──────────────┼─────────┤
│ Total Revenue       │ $48,420.00   │ $42,100.00   │ +15.0% ↑│
│ Avg Daily Revenue   │ $9,684.00    │ $8,420.00    │ +15.0% ↑│
│ Total Orders        │ 841          │ 798          │ +5.4% ↑ │
└─────────────────────┴──────────────┴──────────────┴─────────┘
```

**Implementation:**
- Load previous period data (CSV or cached JSON metrics)
- Calculate delta and percentage change for numeric metrics
- Add comparison column to tables
- Use arrows (↑ ↓) and colors (green/red) for visual changes
- Charts show dual lines (current vs previous)

#### 3.5 Interactive Mode

**Problem:** CLI requires knowing all flags upfront

**Enhancement:**
```python
parser.add_argument(
    '--interactive',
    action='store_true',
    help='Interactive mode with guided prompts'
)
```

**Usage:**
```bash
$ python report_generator.py --interactive

╔══════════════════════════════════════════╗
║  Automated Report Generator - Setup      ║
╚══════════════════════════════════════════╝

Data Source:
  1. CSV files
  2. Database
  3. API
  4. Google Sheets
? Select data source: 1

? CSV data directory [sample_data]: /data/q4

? Output directory [output]: /reports

Report Customization:
? Report title [Business Operations Report]: Q4 2024 Sales
? Include charts? [Y/n]: Y
? Include inventory section? [Y/n]: n

Delivery:
? Send email? [y/N]: y
? Recipient emails (comma-separated): john@example.com, jane@example.com

Generating report... ████████████████████ 100%

✓ Report generated successfully!
  Location: /reports/business_report_20251117.pdf

? Save these settings for next time? [Y/n]: Y
  Saved to: report_config.yaml
```

**Implementation:**
- Use `questionary` or `PyInquirer` for interactive prompts
- Collect all settings interactively
- Generate report with collected settings
- Offer to save settings to config file at end

---

## CLI Architecture Redesign

### Proposed Subcommand Structure

**Current (flat):**
```bash
python report_generator.py --data-dir DIR --email --verbose
```

**Proposed (subcommands):**
```bash
python report_generator.py <command> [options]

Commands:
  generate    Generate a new report (default)
  validate    Validate CSV files without generating
  schedule    Schedule automated report generation
  config      Manage configuration files
  serve       Start web UI server (bonus feature)
```

**Example Usage:**
```bash
# Generate report (default command)
python report_generator.py generate --data-dir /data --email

# Can omit 'generate' (backward compatible)
python report_generator.py --data-dir /data --email

# Validate data
python report_generator.py validate --data-dir /data

# Schedule daily report
python report_generator.py schedule --cron "0 8 * * *" --config daily_report.yaml

# Create config interactively
python report_generator.py config create --interactive

# List scheduled reports
python report_generator.py schedule list

# Start web UI (advanced)
python report_generator.py serve --port 8080
```

**Implementation:**
```python
import argparse

parser = argparse.ArgumentParser(...)
subparsers = parser.add_subparsers(dest='command', help='Available commands')

# Generate command (default)
generate_parser = subparsers.add_parser('generate', help='Generate report')
generate_parser.add_argument('--data-dir', ...)
generate_parser.add_argument('--email', ...)

# Validate command
validate_parser = subparsers.add_parser('validate', help='Validate inputs')
validate_parser.add_argument('--data-dir', ...)

# Schedule command
schedule_parser = subparsers.add_parser('schedule', help='Schedule reports')
schedule_parser.add_argument('--cron', ...)

# Config command
config_parser = subparsers.add_parser('config', help='Manage configs')
config_parser.add_argument('action', choices=['create', 'edit', 'list'])

args = parser.parse_args()

# Default to 'generate' if no command specified (backward compat)
if args.command is None:
    args.command = 'generate'

# Route to appropriate handler
if args.command == 'generate':
    generate_report(...)
elif args.command == 'validate':
    validate_inputs(...)
elif args.command == 'schedule':
    schedule_reports(...)
```

---

## User Experience Improvements

### 1. Better Help Text

**Current:**
```bash
$ python report_generator.py --help

usage: report_generator.py [-h] [--data-dir DIR] [--output-dir DIR] [--email] [--verbose]

Automated Report Generator - Generate professional reports from CSV data

optional arguments:
  -h, --help         show this help message and exit
  --data-dir DIR     Directory containing CSV data files (default: sample_data)
  --output-dir DIR   Directory for output files (default: output)
  --email            Send report via email after generation
  --verbose          Enable verbose logging
```

**Enhanced (with groups and better descriptions):**
```bash
$ python report_generator.py --help

usage: report_generator.py [command] [options]

Automated Report Generator v1.1
Generate professional PDF reports from CSV data with charts and email delivery.

Commands:
  generate         Generate a new report (default)
  validate         Validate CSV files without generating report
  schedule         Schedule automated report generation
  config           Manage configuration files

Input Options:
  --data-dir DIR              Directory containing CSV files [default: sample_data]
  --sales-file FILE           Sales data CSV filename [default: sales_data.csv]
  --customer-file FILE        Customer data CSV filename [default: customer_data.csv]
  --inventory-file FILE       Inventory data CSV filename [default: inventory_data.csv]

Output Options:
  --output-dir DIR            Output directory for reports [default: output]
  --format {pdf,html,json}    Output format [default: pdf]
  --title TEXT                Report title [default: Business Operations Report]

Report Content:
  --include-sections SECTIONS Include specific sections (sales, customers, inventory, charts)
  --exclude-sections SECTIONS Exclude specific sections
  --no-charts                 Skip chart generation (faster processing)

Delivery:
  --email                     Send report via email
  --email-to EMAIL [EMAIL]    Recipient email addresses
  --email-from EMAIL          Sender email address
  --slack-webhook URL         Slack webhook for notifications

Other Options:
  --config FILE               Load settings from config file (YAML/JSON)
  --save-config FILE          Save current settings to config file
  --validate                  Validate inputs without generating (dry-run)
  --verbose                   Enable debug logging
  --quiet                     Suppress all output except errors
  --version                   Show version and exit

Examples:
  # Basic report generation
  python report_generator.py

  # Custom data and email delivery
  python report_generator.py --data-dir /data/q4 --email --email-to team@company.com

  # Sales-only report with custom title
  python report_generator.py --include-sections sales charts --title "Q4 Sales Summary"

  # Validate data before generating
  python report_generator.py --validate --data-dir /data/q4

  # Use config file for complex setups
  python report_generator.py --config quarterly_report.yaml

For more examples and documentation: https://github.com/yourname/automated-report-generator
```

### 2. Colored Output & Formatting

**Use `rich` library for beautiful terminal output:**
```python
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, BarColumn
from rich.table import Table
from rich import print as rprint

console = Console()

# Success message
console.print("[bold green]✓[/bold green] Report generated successfully!")

# Error message
console.print("[bold red]✗[/bold red] Error: sales_data.csv not found", style="bold red")

# Progress bar
with Progress(SpinnerColumn(), BarColumn(), console=console) as progress:
    task = progress.add_task("[cyan]Generating charts...", total=3)
    # ...update progress...

# Summary table
table = Table(title="Report Summary")
table.add_column("Metric", style="cyan")
table.add_column("Value", style="magenta")
table.add_row("Total Revenue", "$48,420.00")
table.add_row("Processing Time", "2.5s")
console.print(table)
```

### 3. Smart Defaults & Auto-Detection

**Auto-detect CSV files if filenames don't match defaults:**
```python
def auto_detect_csv_files(data_dir):
    """Auto-detect CSV files in data directory."""
    csv_files = list(Path(data_dir).glob('*.csv'))

    # Try to match by column patterns
    for csv_file in csv_files:
        df = pd.read_csv(csv_file, nrows=5)
        if {'date', 'revenue'}.issubset(df.columns):
            print(f"Auto-detected sales file: {csv_file.name}")
            # Use this file...
```

**Auto-select reasonable report title based on data:**
```python
def generate_auto_title(sales_df):
    """Generate smart report title based on date range."""
    min_date = sales_df['date'].min()
    max_date = sales_df['date'].max()

    # If within same month: "October 2024 Sales Report"
    if min_date.month == max_date.month:
        return f"{min_date.strftime('%B %Y')} Sales Report"

    # If Q1/Q2/Q3/Q4: "Q4 2024 Sales Report"
    quarter = (min_date.month - 1) // 3 + 1
    if max_date.month == quarter * 3:
        return f"Q{quarter} {min_date.year} Sales Report"

    # Otherwise: "Jan 1 - Dec 31, 2024 Sales Report"
    return f"{min_date.strftime('%b %d')} - {max_date.strftime('%b %d, %Y')} Sales Report"
```

### 4. Environment Variable Support

**Load sensitive values from environment:**
```bash
# Set via environment
export SMTP_SERVER=smtp.gmail.com
export SMTP_PORT=587
export SMTP_USER=reports@company.com
export SMTP_PASSWORD=mypassword
export REPORT_EMAIL_TO=team@company.com

# Run without CLI args
python report_generator.py --email
```

**Priority order:**
1. CLI arguments (highest priority)
2. Config file values
3. Environment variables
4. Defaults (lowest priority)

---

## Migration Guide (Backward Compatibility)

### Ensuring Existing Usage Still Works

**Current usage:**
```bash
python report_generator.py --data-dir sample_data --output-dir output --email
```

**Still works after all enhancements ✓**

**Backward compatibility strategy:**
1. **All new flags are optional** with sensible defaults
2. **Existing flags keep same names** (don't rename `--data-dir`, etc.)
3. **Default behavior unchanged** (running with no args still works)
4. **Deprecation warnings** for any removed features (with migration path)
5. **Version flag** to identify breaking changes: `python report_generator.py --version`

### Deprecation Policy

If a flag must be removed/changed:
```python
parser.add_argument(
    '--old-flag',
    help=argparse.SUPPRESS  # Hide from help
)

# In code:
if args.old_flag:
    warnings.warn(
        "--old-flag is deprecated and will be removed in v2.0. "
        "Use --new-flag instead.",
        DeprecationWarning
    )
    args.new_flag = args.old_flag  # Auto-migrate
```

---

## Implementation Priority Matrix

| Feature | Phase | Complexity | User Value | Priority Score | Implement By |
|---------|-------|------------|------------|----------------|--------------|
| Progress indicators | 1 | Low | High | ⭐⭐⭐⭐⭐ | Nov 18 |
| `--validate` flag | 1 | Low | High | ⭐⭐⭐⭐⭐ | Nov 18 |
| Flexible CSV filenames | 1 | Low | High | ⭐⭐⭐⭐⭐ | Nov 19 |
| Custom title/subtitle | 1 | Low | Medium | ⭐⭐⭐⭐ | Nov 19 |
| Better error messages | 1 | Medium | High | ⭐⭐⭐⭐⭐ | Nov 20 |
| Section control | 2 | Medium | High | ⭐⭐⭐⭐ | Nov 25 |
| Config file support | 2 | Medium | High | ⭐⭐⭐⭐ | Nov 26 |
| Email CLI config | 2 | Low | Medium | ⭐⭐⭐ | Nov 27 |
| HTML/JSON formats | 2 | High | Medium | ⭐⭐⭐ | Nov 28 |
| Chart customization | 2 | Medium | Low | ⭐⭐ | Dec 2 |
| Webhook integration | 3 | Medium | Medium | ⭐⭐⭐ | Dec 3 |
| Database connectors | 3 | High | High | ⭐⭐⭐⭐ | Dec 4 |
| Scheduling/daemon | 3 | High | Medium | ⭐⭐⭐ | Dec 5 |
| Diff/compare mode | 3 | High | Medium | ⭐⭐⭐ | Dec 9 |
| Interactive mode | 3 | Medium | Low | ⭐⭐ | Dec 10 |
| Subcommand structure | 2 | Medium | Low | ⭐⭐ | Dec 11 |

**Legend:**
- ⭐⭐⭐⭐⭐: Critical (implement immediately)
- ⭐⭐⭐⭐: High value (implement soon)
- ⭐⭐⭐: Medium value (nice to have)
- ⭐⭐: Low value (stretch goal)

---

## Testing Strategy for CLI Changes

### Unit Tests for Argparse

```python
def test_default_arguments():
    """Test default values are applied correctly."""
    args = parser.parse_args([])
    assert args.data_dir == 'sample_data'
    assert args.output_dir == 'output'
    assert args.email is False
    assert args.verbose is False

def test_custom_data_dir():
    """Test custom data directory."""
    args = parser.parse_args(['--data-dir', '/custom/path'])
    assert args.data_dir == '/custom/path'

def test_config_file_loading(tmpdir):
    """Test loading arguments from config file."""
    config_file = tmpdir / 'config.yaml'
    config_file.write_text('data_dir: /from/config\nemail: true\n')

    args = load_config(str(config_file))
    assert args['data_dir'] == '/from/config'
    assert args['email'] is True

def test_cli_overrides_config(tmpdir):
    """Test CLI args take precedence over config file."""
    config_file = tmpdir / 'config.yaml'
    config_file.write_text('data_dir: /from/config\n')

    args = parser.parse_args(['--config', str(config_file), '--data-dir', '/from/cli'])
    assert args.data_dir == '/from/cli'  # CLI wins
```

### Integration Tests for CLI Workflows

```python
def test_cli_validate_mode(capsys):
    """Test --validate flag performs dry-run."""
    sys.argv = ['report_generator.py', '--validate', '--data-dir', 'sample_data']
    main()

    captured = capsys.readouterr()
    assert '✓ Checking data directory' in captured.out
    assert 'Ready to generate report' in captured.out
    # Should NOT create PDF
    assert not Path('output/business_report*.pdf').exists()

def test_cli_email_delivery_mock(mock_smtp):
    """Test email delivery via CLI."""
    sys.argv = [
        'report_generator.py',
        '--email',
        '--email-to', 'test@example.com',
        '--email-from', 'sender@example.com'
    ]
    main()

    # Verify SMTP was called
    mock_smtp.assert_called_once()
```

---

## Documentation Updates Required

### README.md Changes

Add comprehensive **Usage** section:
```markdown
## Usage

### Basic Usage
```bash
# Generate report from sample data
python report_generator.py

# Use your own data
python report_generator.py --data-dir /path/to/data

# Send report via email
python report_generator.py --email --email-to team@company.com
```

### Advanced Usage
```bash
# Validate data before generating
python report_generator.py --validate

# Custom report with only sales data
python report_generator.py --title "Q4 Sales" --include-sections sales charts

# Multiple output formats
python report_generator.py --formats pdf html json

# Use config file for complex setups
python report_generator.py --config quarterly_report.yaml
```

### Configuration Files
...
```

### New File: CLI_REFERENCE.md

Complete CLI flag reference with examples for each flag.

### New File: CONFIG_SCHEMA.md

Document YAML/JSON config file schema with examples.

---

## Summary: CLI Evolution Roadmap

```
v1.0 (Current)          v1.1 (Phase 1)       v1.2 (Phase 2)       v1.3 (Phase 3)
─────────────           ──────────────       ──────────────       ──────────────
Basic flags         →   Validation         → Config files      → Automation
  --data-dir              --validate          --config             --schedule
  --output-dir            Progress bars       Section control      --daemon
  --email                 Better errors       Custom filenames     Webhooks
  --verbose               --title             Email CLI config     Database sources
                          --quiet             HTML/JSON output     Diff mode
                                              Chart styles         Interactive mode

Timeline:               Timeline:            Timeline:            Timeline:
Delivered ✓             Nov 17-21            Nov 24-28            Dec 1-5
```

**End Goal:** A powerful, flexible CLI that serves:
- **Beginners**: Simple defaults, interactive mode
- **Power users**: Config files, advanced customization
- **Automation**: Scheduling, webhooks, CI/CD integration
- **Enterprise**: Database connectors, multi-format output, branding

---

**END OF CLI ENHANCEMENT PLAN**
