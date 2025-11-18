"""
Unit tests for DataValidator class.
"""
import pytest
import pandas as pd
import sys
from pathlib import Path

# Add parent directory to path to import report_generator
sys.path.insert(0, str(Path(__file__).parent.parent))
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


class TestDataValidatorValidateDataFrame:
    """Test suite for DataValidator.validate_dataframe()"""

    def test_valid_dataframe_with_required_cols(self):
        """DV-10: Valid DataFrame with required cols returns (True, "")."""
        df = pd.DataFrame({'a': [1, 2], 'b': [3, 4]})
        validator = DataValidator()
        is_valid, msg = validator.validate_dataframe(df, required_columns=['a', 'b'])
        assert is_valid is True
        assert msg == ""

    def test_dataframe_missing_required_column(self):
        """DV-11: DataFrame missing required column returns error."""
        df = pd.DataFrame({'a': [1, 2]})
        validator = DataValidator()
        is_valid, msg = validator.validate_dataframe(df, required_columns=['a', 'b'])
        assert is_valid is False
        assert "Missing required columns" in msg
        assert "'b'" in msg

    def test_empty_dataframe(self):
        """DV-12: Empty DataFrame returns (False, "DataFrame is empty")."""
        df = pd.DataFrame()
        validator = DataValidator()
        is_valid, msg = validator.validate_dataframe(df)
        assert is_valid is False
        assert "DataFrame is empty" in msg


class TestDataValidatorCleanDataFrame:
    """Test suite for DataValidator.clean_dataframe()"""

    def test_remove_completely_empty_rows(self):
        """DV-18: Remove completely empty rows."""
        df = pd.DataFrame({
            'a': [1, None, 3],
            'b': [2, None, 4]
        })
        validator = DataValidator()
        result = validator.clean_dataframe(df)
        assert len(result) == 2  # Middle row removed
        assert result['a'].tolist() == [1, 3]

    def test_strip_whitespace_from_strings(self):
        """DV-19: Strip whitespace from string columns."""
        df = pd.DataFrame({
            'name': [' Alice ', 'Bob  ', '  Charlie']
        })
        validator = DataValidator()
        result = validator.clean_dataframe(df)
        assert result['name'].tolist() == ['Alice', 'Bob', 'Charlie']


class TestDataValidatorHelpers:
    """Test suite for new validator helper methods"""

    def test_validate_numeric_column_valid(self):
        """Numeric column validation succeeds for valid data."""
        df = pd.DataFrame({'revenue': [100, 200, 300]})
        is_valid, msg = DataValidator.validate_numeric_column(df, 'revenue')
        assert is_valid is True
        assert msg == ""

    def test_validate_numeric_column_invalid(self):
        """Numeric column validation fails for non-numeric data."""
        df = pd.DataFrame({'revenue': [100, 'abc', 300]})
        is_valid, msg = DataValidator.validate_numeric_column(df, 'revenue')
        assert is_valid is False
        assert "non-numeric values" in msg

    def test_validate_date_column_valid(self):
        """Date column validation succeeds for valid dates."""
        df = pd.DataFrame({'date': ['2024-01-01', '2024-01-02']})
        is_valid, msg = DataValidator.validate_date_column(df, 'date')
        assert is_valid is True
        assert msg == ""

    def test_validate_date_column_invalid(self):
        """Date column validation fails for unparseable dates."""
        df = pd.DataFrame({'date': ['2024-01-01', 'invalid-date']})
        is_valid, msg = DataValidator.validate_date_column(df, 'date')
        assert is_valid is False
        assert "unparseable dates" in msg

    def test_validate_categorical_column_valid(self):
        """Categorical column validation succeeds for expected values."""
        df = pd.DataFrame({'status': ['OK', 'LOW', 'OK']})
        is_valid, msg = DataValidator.validate_categorical_column(
            df, 'status', expected_values=['OK', 'LOW']
        )
        assert is_valid is True
        assert msg == ""

    def test_validate_categorical_column_unexpected_values(self):
        """Categorical column validation fails for unexpected values."""
        df = pd.DataFrame({'status': ['OK', 'INVALID', 'LOW']})
        is_valid, msg = DataValidator.validate_categorical_column(
            df, 'status', expected_values=['OK', 'LOW']
        )
        assert is_valid is False
        assert "unexpected values" in msg

    def test_normalize_categorical_column_lowercase(self):
        """Normalize categorical column to lowercase."""
        df = pd.DataFrame({'region': ['NORTH', 'South', 'EaSt']})
        result = DataValidator.normalize_categorical_column(df, 'region', method='lower')
        assert result['region'].tolist() == ['north', 'south', 'east']

    def test_validate_column_range_valid(self):
        """Column range validation succeeds for values in range."""
        df = pd.DataFrame({'stock': [50, 75, 100]})
        is_valid, msg = DataValidator.validate_column_range(df, 'stock', min_value=0, max_value=150)
        assert is_valid is True
        assert msg == ""

    def test_validate_column_range_out_of_bounds(self):
        """Column range validation fails for values out of range."""
        df = pd.DataFrame({'stock': [50, 200, 100]})
        is_valid, msg = DataValidator.validate_column_range(df, 'stock', min_value=0, max_value=150)
        assert is_valid is False
        assert "above maximum" in msg
