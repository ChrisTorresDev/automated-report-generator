"""
Unit tests for DataAggregator class.
"""
import pytest
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))
from report_generator import DataAggregator


class TestDataAggregatorLoadCSV:
    """Test suite for DataAggregator.load_csv()"""

    def test_load_valid_sales_data(self, test_data_dir):
        """DA-01: Load valid sales data returns DataFrame."""
        aggregator = DataAggregator(str(test_data_dir))
        df = aggregator.load_csv('sales_data.csv', required_columns=['date', 'revenue'])
        assert df is not None
        assert len(df) == 3
        assert 'date' in df.columns
        assert 'revenue' in df.columns

    def test_file_not_found(self, test_data_dir, caplog):
        """DA-02: File not found returns None and logs error."""
        aggregator = DataAggregator(str(test_data_dir))
        df = aggregator.load_csv('missing.csv')
        assert df is None
        assert 'File not found' in caplog.text


class TestDataAggregatorAggregateSales:
    """Test suite for DataAggregator.aggregate_sales_data()"""

    def test_complete_sales_data(self, test_data_dir):
        """DA-10: Complete sales data returns all metrics."""
        aggregator = DataAggregator(str(test_data_dir))
        metrics = aggregator.aggregate_sales_data()

        assert 'total_revenue' in metrics
        assert 'avg_daily_revenue' in metrics
        assert 'total_quantity' in metrics
        assert 'revenue_by_region' in metrics
        assert 'revenue_by_product' in metrics
        assert 'daily_revenue' in metrics
        assert 'date_range' in metrics

        # Verify calculations
        assert metrics['total_revenue'] == 3000.0
        assert metrics['total_quantity'] == 60

    def test_missing_sales_file(self, tmp_path, caplog):
        """DA-11: Missing sales_data.csv returns empty dict."""
        aggregator = DataAggregator(str(tmp_path))
        metrics = aggregator.aggregate_sales_data()
        assert metrics == {}
        assert 'File not found' in caplog.text

    def test_sales_data_missing_revenue_column(self, tmp_path, caplog):
        """DA-12: Sales data missing 'revenue' column returns empty dict."""
        # Create CSV without revenue column
        csv_path = tmp_path / 'sales_data.csv'
        csv_path.write_text('date,region,product\n2024-01-01,North,Widget A\n')

        aggregator = DataAggregator(str(tmp_path))
        metrics = aggregator.aggregate_sales_data()
        assert metrics == {}
        assert 'Missing required columns' in caplog.text


class TestDataAggregatorAggregateCustomer:
    """Test suite for DataAggregator.aggregate_customer_data()"""

    def test_customer_data_date_column_required(self, tmp_path, caplog):
        """DA-32: Customer data requires 'date' column (bug fix verification)."""
        # Create CSV without date column
        csv_path = tmp_path / 'customer_data.csv'
        csv_path.write_text('new_customers,returning_customers,total_orders\n12,45,156\n')

        aggregator = DataAggregator(str(tmp_path))
        metrics = aggregator.aggregate_customer_data()
        assert metrics == {}
        # Should now properly validate that date column is required
        assert 'Missing required columns' in caplog.text or 'Column' in caplog.text
