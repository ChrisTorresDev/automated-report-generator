# Changelog
All notable changes to the Automated Report Generator project.

## [Unreleased] - 2025-11-17

### Added
- **Data Validation Enhancements**
  - Added `validate_numeric_column()` method to ensure columns contain only numeric values
  - Added `validate_date_column()` method to check date parsing compatibility
  - Added `validate_categorical_column()` method with case-insensitive option
  - Added `normalize_categorical_column()` method for consistent string matching
  - Added `validate_column_range()` method to check numeric boundaries

- **Email Configuration Hardening**
  - Added `validate_email_address()` static method with regex validation
  - Added `validate_config()` method with comprehensive error messages
  - Improved SMTP configuration validation with helpful troubleshooting tips
  - Added Gmail App Password guidance in error messages
  - Added port validation (1-65535 range check)

- **Structured Logging**
  - Added `configure_logging()` function with format options (text/JSON)
  - Added JSON log formatter for structured logging
  - Implemented log rotation (10MB max file size, 5 backups)
  - Added `--log-format` CLI flag (choices: text, json)
  - Added automatic log level configuration based on `--verbose` flag

- **Comprehensive Test Suite**
  - Created 29 automated tests with 73% code coverage
  - Added `tests/conftest.py` with shared pytest fixtures
  - Added `tests/test_data_validator.py` (16 tests covering validators)
  - Added `tests/test_data_aggregator.py` (6 tests covering aggregation)
  - Added `tests/test_chart_regression.py` (5 tests with image hashing)
  - Added `tests/test_integration.py` (2 end-to-end tests)
  - Created `tests/run_integration_test.sh` for automated artifact validation

- **Documentation**
  - Added `SCHEMA_CHECKLIST.md` (450+ lines) documenting all CSV column assumptions
  - Added `PDF_ASSEMBLY_FLOW.md` (600+ lines) with detailed sequence diagrams
  - Added `TESTING_STRATEGY.md` (850+ lines) with comprehensive test matrix
  - Added `CLI_ENHANCEMENT_PLAN.md` (700+ lines) with 3-phase roadmap
  - Added `DEMO_STORYBOARD.md` with video script and screenshot plan
  - Updated `README.md` with Testing section (90+ lines)
  - Updated `QUICKSTART.md` with testing instructions
  - Updated `PORTFOLIO.md` with new features and capabilities

### Fixed
- **Critical Bug Fix**: Added 'date' to required columns in `aggregate_customer_data()` (DA-32)
  - Previously, code called `pd.to_datetime(df['date'])` without validating column exists
  - Now properly validates date column is present before processing
  - Prevents KeyError crashes when customer_data.csv is missing date column

### Changed
- Replaced basic email validation with comprehensive `validate_config()` method
- Enhanced error messages throughout EmailSender class with actionable fixes
- Updated logging configuration from `basicConfig` to sophisticated `configure_logging()`
- Improved project structure documentation to include tests directory

### Performance
- Test suite executes in < 2 seconds (29 tests)
- Report generation maintains ~2.5 second runtime for sample data
- Log rotation prevents unbounded log file growth

### Technical Debt Addressed
- Removed hardcoded error messages (replaced with structured validation)
- Added proper type hints to new validator methods
- Implemented log rotation to prevent disk space issues
- Created baseline hashes for chart regression testing

---

## Version History

### [1.0.0] - 2025-11-16 (Initial Release)
- Initial implementation of report generator
- Basic CSV data aggregation
- Chart generation (bar, pie, line)
- PDF report creation
- Email sending functionality
- Sample data and documentation

---

## Upgrade Guide

### From 1.0.0 to Current

**No breaking changes** - all new features are backward compatible.

#### New CLI Options Available
```bash
# Use JSON logging for monitoring/debugging
python report_generator.py --log-format json

# Verbose mode now integrates with log format
python report_generator.py --verbose --log-format json
```

#### Email Configuration
If you experience email sending issues, the new validation will provide helpful error messages:
```bash
python report_generator.py --email
# Will now show detailed validation errors with fixes
```

#### Testing
To verify your installation:
```bash
pip install pytest pytest-cov
pytest tests/
```

---

## Known Issues

None at this time. All P0 bugs have been fixed.

---

## Future Enhancements (Planned)

See `CLI_ENHANCEMENT_PLAN.md` for detailed roadmap:

**Phase 1 (Nov 17-21):**
- [ ] Add `--validate` flag for dry-run mode
- [ ] Add progress indicators using `rich` library
- [ ] Add flexible CSV filename configuration
- [ ] Add custom report title/subtitle options

**Phase 2 (Nov 24-28):**
- [ ] Config file support (YAML/JSON)
- [ ] Section control (modular reports)
- [ ] Multiple output formats (HTML, JSON, Excel)
- [ ] Chart customization options

**Phase 3 (Dec 1-5):**
- [ ] Scheduling & daemon mode
- [ ] Webhook integrations (Slack, Discord)
- [ ] Database connectors
- [ ] Diff/compare mode for period-over-period analysis

---

## Contributors

- Primary Developer: [Your Name]
- Testing Strategy: Automated test suite
- Documentation: Comprehensive guides and architecture docs

---

## License

MIT License - See LICENSE file for details
