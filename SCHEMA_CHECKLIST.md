# Data Schema Checklist
**Generated:** November 17, 2025
**Purpose:** Document all CSV column assumptions for the Automated Report Generator

## Overview
This checklist defines the expected schema, data types, and validation rules for each CSV data source used by the report generator. Use this as a reference when troubleshooting data issues or adapting the tool for new data sources.

---

## 1. Sales Data (`sales_data.csv`)

### Required Columns
| Column | Data Type | Format/Range | Validation Rule | Used For |
|--------|-----------|--------------|-----------------|----------|
| `date` | datetime | YYYY-MM-DD | Must be parseable by `pd.to_datetime()` | Date range display, daily aggregation, time series charts |
| `revenue` | float | Positive numbers | Must be numeric, typically > 0 | Total revenue, averages, regional/product breakdowns |

### Optional Columns (gracefully degraded if missing)
| Column | Data Type | Format/Range | Validation Rule | Used For |
|--------|-----------|--------------|-----------------|----------|
| `quantity` | integer | Positive integers | Numeric, typically > 0 | Total quantity sold metric |
| `region` | string | Categorical | No whitespace (auto-trimmed) | Revenue by region chart, regional analysis |
| `product` | string | Categorical | No whitespace (auto-trimmed) | Revenue by product chart, product analysis |

### Business Logic Assumptions
- **Date handling**: Code converts `date` column via `pd.to_datetime()` - will fail if unparseable
- **Revenue aggregation**: Uses `.sum()` and `.mean()` - assumes all values are numeric
- **Regional analysis**: If `region` column present, groups by exact string match (case-sensitive)
- **Product analysis**: If `product` column present, groups by exact string match (case-sensitive)
- **Daily aggregation**: Groups multiple rows per date to compute daily totals

### Known Values (from sample data)
- **Regions**: North, South, East, West
- **Products**: Widget A, Widget B, Widget C
- **Date range**: 2024-01-01 to 2024-01-05 (5 days)

### Validation Behavior
- **Missing file**: Returns empty dict `{}`, logs error
- **Empty DataFrame**: Returns empty dict `{}`, logs error
- **Missing required columns**: Returns empty dict `{}`, logs error with missing column names
- **Missing optional columns**: Continues with degraded functionality, sets affected metrics to 0 or `{}`

---

## 2. Customer Data (`customer_data.csv`)

### Assumed Required Columns
| Column | Data Type | Format/Range | Validation Rule | Used For |
|--------|-----------|--------------|-----------------|----------|
| `date` | datetime | YYYY-MM-DD | Must be parseable by `pd.to_datetime()` | Time series analysis, date range |

**NOTE**: Code calls `load_csv()` without `required_columns` parameter, so technically no columns are strictly required. However, `date` conversion happens without null checks, so missing/invalid dates will cause exceptions.

### Optional Columns
| Column | Data Type | Format/Range | Validation Rule | Used For |
|--------|-----------|--------------|-----------------|----------|
| `new_customers` | integer | Non-negative integers | Numeric | Total new customers metric, growth analysis |
| `returning_customers` | integer | Non-negative integers | Numeric | Total returning customers, retention analysis |
| `total_orders` | integer | Non-negative integers | Numeric | Total orders, average daily orders |

### Business Logic Assumptions
- **Date handling**: Unconditional `pd.to_datetime()` conversion - will raise exception if column missing or unparseable
- **Customer metrics**: Uses `.sum()` for totals, `.mean()` for averages - assumes numeric data
- **Column existence**: Checks `if 'column_name' in df.columns` before accessing - safe for missing columns

### Known Values (from sample data)
- **Date range**: 2024-01-01 to 2024-01-05 (5 days)
- **New customers**: 12-18 per day
- **Returning customers**: 45-55 per day
- **Total orders**: 156-178 per day

### Validation Behavior
- **Missing file**: Returns empty dict `{}`, logs error
- **Missing date column**: Raises `KeyError` exception (not gracefully handled)
- **Missing optional columns**: Returns 0 for affected metrics

---

## 3. Inventory Data (`inventory_data.csv`)

### No Strictly Required Columns
**NOTE**: Code calls `load_csv()` without `required_columns` parameter. All columns are treated as optional.

### Optional Columns
| Column | Data Type | Format/Range | Validation Rule | Used For |
|--------|-----------|--------------|-----------------|----------|
| `stock_level` | integer | Non-negative integers | Numeric | Total stock calculation, low stock detection |
| `status` | string | Categorical: "OK", "LOW", etc. | Exact string match (case-sensitive) | Low stock item count, filtering |
| `product` | string | Categorical | No whitespace (auto-trimmed) | Stock by product aggregation |
| `warehouse` | string | Categorical | No whitespace (auto-trimmed) | Low stock detail reporting |

### Business Logic Assumptions
- **No date handling**: Unlike sales/customer data, no date conversion performed
- **Stock aggregation**: Uses `.sum()` for totals - assumes numeric stock_level
- **Status filtering**: Uses `df['status'] == 'LOW'` - exact string match, case-sensitive
- **Low stock details**: Extracts specific columns for drill-down reporting

### Known Values (from sample data)
- **Products**: Widget A, Widget B, Widget C
- **Warehouses**: North Warehouse, South Warehouse, East Warehouse, West Warehouse
- **Status values**: "OK", "LOW"
- **Stock levels**: Range from 67 to 423 units
- **Reorder points**: 100 for Widget A/C, 150 for Widget B

### Validation Behavior
- **Missing file**: Returns empty dict `{}`, logs error
- **Missing columns**: Returns 0, empty dict `{}`, or empty list `[]` for affected metrics
- **Invalid status values**: Items with status != 'LOW' won't appear in low stock details

---

## 4. Cross-Cutting Validation Rules

### File-Level Validation
- **File existence**: Checked via `os.path.exists()` before loading
- **File extension**: Must end with `.csv` (case-sensitive)
- **Readability**: Attempts `pd.read_csv(nrows=1)` to verify file can be opened
- **Empty files**: Rejected with error if DataFrame is completely empty after loading

### Data Cleaning (applied to all CSVs)
- **Empty rows**: Rows with all null values dropped via `dropna(how='all')`
- **Whitespace**: All string columns stripped of leading/trailing whitespace
- **Null columns warning**: Logs warning if any column is 100% null values

### DataFrame-Level Validation
- **Empty check**: Returns error if DataFrame is `None` or `.empty` is `True`
- **Required columns**: If specified, checks via set difference - reports missing columns
- **Null column detection**: Identifies columns with all null values (warning only, not error)

---

## 5. Data Type Conversion Patterns

### Datetime Conversion
**Pattern used:** `df['date'] = pd.to_datetime(df['date'])`

**Behaviors:**
- Attempts automatic format detection
- Common formats: `YYYY-MM-DD`, `MM/DD/YYYY`, `DD-MM-YYYY`, etc.
- **Failure mode**: Raises `ValueError` or `TypeError` if unparseable
- **No error handling**: Not wrapped in try/except - will crash aggregation method

### Numeric Operations
**Patterns used:** `.sum()`, `.mean()`, `.groupby().sum()`

**Behaviors:**
- Pandas automatically excludes NaN values from calculations
- Non-numeric values in numeric columns will raise `TypeError`
- **No explicit type checking**: Assumes CSV columns contain appropriate data types

### String Operations
**Pattern used:** `df[col] = df[col].astype(str).str.strip()`

**Behaviors:**
- Converts all values to string (even if already string)
- Strips leading/trailing whitespace
- NaN values become string `"nan"` after conversion

---

## 6. Known Limitations & Edge Cases

### 1. Date Column Handling
**Issue:** `customer_data.csv` performs date conversion without checking if column exists
**Location:** `report_generator.py:222`
**Impact:** Raises `KeyError` if `date` column missing (not gracefully handled like optional columns)
**Recommendation:** Add date column to required_columns or wrap in try/except

### 2. Case-Sensitive String Matching
**Issue:** Region/product/status values are case-sensitive
**Example:** "LOW" != "low", "North" != "north"
**Impact:** Data with inconsistent casing won't aggregate correctly
**Recommendation:** Convert categorical columns to lowercase/uppercase before grouping

### 3. Hardcoded Filenames
**Issue:** Aggregator methods hardcode exact filenames: `sales_data.csv`, `customer_data.csv`, `inventory_data.csv`
**Location:** Lines 184, 217, 245
**Impact:** Cannot process files with different names without code modification
**Recommendation:** Add filename configuration via CLI arguments or config file

### 4. No Schema Version Management
**Issue:** No mechanism to detect schema changes or version mismatches
**Impact:** If CSV structure changes, failures occur at runtime with generic pandas errors
**Recommendation:** Add schema version header or validation manifest

### 5. Numeric Column Assumptions
**Issue:** Code assumes certain columns are numeric but doesn't validate
**Columns affected:** `revenue`, `quantity`, `stock_level`, `new_customers`, `returning_customers`, `total_orders`
**Impact:** Non-numeric values cause `TypeError` during aggregation
**Recommendation:** Add explicit type validation in `validate_dataframe()`

### 6. Missing Date Handling in Inventory
**Issue:** Inventory data has no date column, but real-world inventory is time-dependent
**Impact:** Report shows inventory as static snapshot without date context
**Recommendation:** Consider adding optional `snapshot_date` column for inventory data

---

## 7. Validation Checklist for New Data Sources

When adapting the tool for a new data source, verify:

- [ ] **File naming**: Does filename match what aggregator expects? (or modify code)
- [ ] **Required columns**: Are `date` and `revenue` present in sales data?
- [ ] **Date format**: Can pandas parse the date column automatically?
- [ ] **Numeric columns**: Are revenue, quantity, stock_level, customer counts numeric?
- [ ] **Categorical consistency**: Are region/product/status values consistent (no typos, consistent casing)?
- [ ] **No extra whitespace**: Leading/trailing spaces in string columns?
- [ ] **Empty rows**: Any completely blank rows that need removal?
- [ ] **Header row**: Does file have exactly one header row?
- [ ] **Delimiter**: Is file comma-delimited (not tab or semicolon)?
- [ ] **Encoding**: Is file UTF-8 encoded (or does it need encoding parameter)?

---

## 8. Testing Recommendations

### Unit Test Coverage Needed
1. **Valid schema scenarios**
   - All required columns present with valid data
   - Optional columns present
   - Optional columns missing

2. **Invalid schema scenarios**
   - Missing required columns
   - Empty DataFrames
   - Unparseable date formats
   - Non-numeric values in numeric columns

3. **Edge cases**
   - Single-row DataFrames
   - All null values in optional column
   - Mixed case categorical values
   - Extra whitespace in string columns

### Integration Test Scenarios
1. **Happy path**: Process all three sample CSV files end-to-end
2. **Missing file**: One or more CSV files not present
3. **Malformed CSV**: Invalid CSV syntax (unclosed quotes, wrong delimiter)
4. **Schema mismatch**: CSV with wrong columns
5. **Empty files**: All CSV files exist but are empty

---

## 9. Schema Evolution Strategy

### Adding New Columns (Backward Compatible)
1. Add column to sample CSV files
2. Add optional column handling in aggregation method
3. Update this schema checklist
4. Add unit tests for new column
5. Update README with new functionality

### Removing Columns (Breaking Change)
1. Mark column as deprecated in documentation
2. Add migration guide for users
3. Provide backward compatibility period
4. Remove column handling in code
5. Update sample data and tests
6. Bump major version number

### Changing Column Names (Breaking Change)
1. Support both old and new names during transition
2. Log deprecation warning when old name detected
3. Update documentation and migration guide
4. After transition period, remove old name support
5. Bump major version number

---

## 10. Quick Reference: Column Usage Matrix

| Column | sales_data.csv | customer_data.csv | inventory_data.csv | Validation |
|--------|:--------------:|:------------------:|:------------------:|:-----------|
| `date` | ✅ Required | ⚠️ Assumed required | ❌ Not used | `pd.to_datetime()` |
| `revenue` | ✅ Required | ❌ Not used | ❌ Not used | Numeric, typically > 0 |
| `quantity` | 🔷 Optional | ❌ Not used | ❌ Not used | Numeric |
| `region` | 🔷 Optional | ❌ Not used | ❌ Not used | String, case-sensitive |
| `product` | 🔷 Optional | ❌ Not used | 🔷 Optional | String, case-sensitive |
| `new_customers` | ❌ Not used | 🔷 Optional | ❌ Not used | Numeric |
| `returning_customers` | ❌ Not used | 🔷 Optional | ❌ Not used | Numeric |
| `total_orders` | ❌ Not used | 🔷 Optional | ❌ Not used | Numeric |
| `stock_level` | ❌ Not used | ❌ Not used | 🔷 Optional | Numeric |
| `status` | ❌ Not used | ❌ Not used | 🔷 Optional | String, "OK" or "LOW" |
| `warehouse` | ❌ Not used | ❌ Not used | 🔷 Optional | String |
| `reorder_point` | ❌ Not used | ❌ Not used | 🔷 In sample data only | Not used in code |

**Legend:**
- ✅ Required: Must be present, code will fail if missing
- ⚠️ Assumed required: Not enforced by validation but used without null checks
- 🔷 Optional: Checked before use, gracefully degraded if missing
- ❌ Not used: Column not referenced in current code

---

**END OF SCHEMA CHECKLIST**
