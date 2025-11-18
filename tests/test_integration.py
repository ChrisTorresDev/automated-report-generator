"""
End-to-end integration tests for report generation.
"""
import pytest
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))
from report_generator import generate_report


class TestGenerateReportE2E:
    """End-to-end tests for generate_report()"""

    def test_complete_happy_path(self, test_data_dir, tmp_path):
        """E2E-01: Complete successful report generation."""
        output_dir = tmp_path / 'output'

        # Execute
        result = generate_report(
            data_dir=str(test_data_dir),
            output_dir=str(output_dir),
            send_email=False
        )

        # Assert
        assert result is True

        # Verify PDF created
        pdf_files = list(output_dir.glob('business_report_*.pdf'))
        assert len(pdf_files) == 1
        assert pdf_files[0].stat().st_size > 10000  # At least 10 KB

        # Verify charts created
        assert (output_dir / 'revenue_by_region.png').exists()
        assert (output_dir / 'revenue_by_product.png').exists()
        assert (output_dir / 'daily_trend.png').exists()

    def test_missing_sales_data_csv_aborts(self, tmp_path, caplog):
        """E2E-03: Missing sales_data.csv returns False and aborts."""
        # Create empty data directory (no CSV files)
        data_dir = tmp_path / 'data'
        data_dir.mkdir()
        output_dir = tmp_path / 'output'

        # Execute
        result = generate_report(
            data_dir=str(data_dir),
            output_dir=str(output_dir),
            send_email=False
        )

        # Assert
        assert result is False
        assert 'Failed to aggregate sales data' in caplog.text

        # Verify no PDF created
        if output_dir.exists():
            pdf_files = list(output_dir.glob('business_report_*.pdf'))
            assert len(pdf_files) == 0
