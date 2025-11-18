"""
Shared pytest fixtures for automated report generator tests.
"""
import pytest
import pandas as pd
from pathlib import Path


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
def sample_customer_df():
    """Sample customer DataFrame for testing."""
    return pd.DataFrame({
        'date': pd.to_datetime(['2024-01-01', '2024-01-02', '2024-01-03']),
        'new_customers': [12, 15, 18],
        'returning_customers': [45, 52, 48],
        'total_orders': [156, 167, 171]
    })


@pytest.fixture
def sample_inventory_df():
    """Sample inventory DataFrame for testing."""
    return pd.DataFrame({
        'product': ['Widget A', 'Widget B', 'Widget C'],
        'warehouse': ['North Warehouse', 'South Warehouse', 'East Warehouse'],
        'stock_level': [245, 89, 67],
        'reorder_point': [100, 100, 100],
        'status': ['OK', 'LOW', 'LOW']
    })


@pytest.fixture
def valid_sales_csv(tmp_path, sample_sales_df):
    """Create a valid sales_data.csv file in temp directory."""
    csv_path = tmp_path / 'sales_data.csv'
    sample_sales_df.to_csv(csv_path, index=False)
    return csv_path


@pytest.fixture
def valid_customer_csv(tmp_path, sample_customer_df):
    """Create a valid customer_data.csv file in temp directory."""
    csv_path = tmp_path / 'customer_data.csv'
    sample_customer_df.to_csv(csv_path, index=False)
    return csv_path


@pytest.fixture
def valid_inventory_csv(tmp_path, sample_inventory_df):
    """Create a valid inventory_data.csv file in temp directory."""
    csv_path = tmp_path / 'inventory_data.csv'
    sample_inventory_df.to_csv(csv_path, index=False)
    return csv_path


@pytest.fixture
def test_data_dir(tmp_path, valid_sales_csv, valid_customer_csv, valid_inventory_csv):
    """Create complete test data directory with all CSV files."""
    return tmp_path


@pytest.fixture
def empty_csv(tmp_path):
    """Create an empty CSV file."""
    csv_path = tmp_path / 'empty.csv'
    csv_path.write_text('')
    return csv_path


@pytest.fixture
def malformed_csv(tmp_path):
    """Create a malformed CSV file with unclosed quotes."""
    csv_path = tmp_path / 'malformed.csv'
    csv_path.write_text('col1,col2\n"unclosed,value\n')
    return csv_path
