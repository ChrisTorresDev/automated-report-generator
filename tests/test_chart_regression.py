"""
Chart regression tests using image hashing.

This test suite generates charts and compares them against baseline images
to detect unintended visual changes.
"""
import pytest
import sys
import hashlib
import json
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))
from report_generator import ChartGenerator


class TestChartRegression:
    """Chart regression tests using image hashing"""

    @pytest.fixture
    def chart_gen(self, tmp_path):
        """Create ChartGenerator instance with temp output dir."""
        return ChartGenerator(str(tmp_path))

    @pytest.fixture
    def baseline_dir(self):
        """Directory for storing baseline chart hashes."""
        baseline_dir = Path(__file__).parent / 'fixtures' / 'chart_baselines'
        baseline_dir.mkdir(parents=True, exist_ok=True)
        return baseline_dir

    def compute_image_hash(self, image_path: str) -> str:
        """
        Compute MD5 hash of image file.

        For more sophisticated visual regression testing, consider using
        perceptual hashing (pHash) via imagehash library, which is tolerant
        to minor rendering differences.

        Args:
            image_path: Path to image file

        Returns:
            MD5 hash as hex string
        """
        with open(image_path, 'rb') as f:
            file_hash = hashlib.md5()
            while chunk := f.read(8192):
                file_hash.update(chunk)
        return file_hash.hexdigest()

    def load_or_create_baseline(self, baseline_dir: Path, chart_name: str,
                                 current_hash: str) -> tuple:
        """
        Load baseline hash from file, or create if doesn't exist.

        Args:
            baseline_dir: Directory containing baseline files
            chart_name: Name of the chart (e.g., 'revenue_by_region')
            current_hash: Hash of current chart

        Returns:
            Tuple of (baseline_hash: str, is_new_baseline: bool)
        """
        baseline_file = baseline_dir / f'{chart_name}_hash.txt'

        if baseline_file.exists():
            baseline_hash = baseline_file.read_text().strip()
            return baseline_hash, False
        else:
            # First run - create baseline
            baseline_file.write_text(current_hash)
            return current_hash, True

    def test_revenue_by_region_chart(self, chart_gen, baseline_dir, tmp_path):
        """Regression test for revenue by region bar chart."""
        revenue_data = {
            'North': 12150,
            'South': 12070,
            'East': 11710,
            'West': 12490
        }

        # Generate chart
        chart_path = chart_gen.create_revenue_chart(revenue_data)
        assert Path(chart_path).exists()

        # Compute hash
        current_hash = self.compute_image_hash(chart_path)

        # Compare against baseline
        baseline_hash, is_new = self.load_or_create_baseline(
            baseline_dir, 'revenue_by_region', current_hash
        )

        if is_new:
            pytest.skip(f"Created new baseline for revenue_by_region: {current_hash}")
        else:
            assert current_hash == baseline_hash, (
                f"Revenue by region chart has changed!\n"
                f"Baseline: {baseline_hash}\n"
                f"Current:  {current_hash}\n"
                f"If this change is intentional, delete the baseline file to recreate it:\n"
                f"rm {baseline_dir / 'revenue_by_region_hash.txt'}"
            )

    def test_revenue_by_product_chart(self, chart_gen, baseline_dir, tmp_path):
        """Regression test for revenue by product pie chart."""
        product_data = {
            'Widget A': 16450,
            'Widget B': 15940,
            'Widget C': 16030
        }

        # Generate chart
        chart_path = chart_gen.create_product_chart(product_data)
        assert Path(chart_path).exists()

        # Compute hash
        current_hash = self.compute_image_hash(chart_path)

        # Compare against baseline
        baseline_hash, is_new = self.load_or_create_baseline(
            baseline_dir, 'revenue_by_product', current_hash
        )

        if is_new:
            pytest.skip(f"Created new baseline for revenue_by_product: {current_hash}")
        else:
            assert current_hash == baseline_hash, (
                f"Revenue by product chart has changed!\n"
                f"Baseline: {baseline_hash}\n"
                f"Current:  {current_hash}\n"
                f"If this change is intentional, delete the baseline file to recreate it:\n"
                f"rm {baseline_dir / 'revenue_by_product_hash.txt'}"
            )

    def test_daily_trend_chart(self, chart_gen, baseline_dir, tmp_path):
        """Regression test for daily revenue trend line chart."""
        import pandas as pd

        daily_data = {
            pd.Timestamp('2024-01-01'): 8630,
            pd.Timestamp('2024-01-02'): 9500,
            pd.Timestamp('2024-01-03'): 9350,
            pd.Timestamp('2024-01-04'): 10450,
            pd.Timestamp('2024-01-05'): 10490
        }

        # Generate chart
        chart_path = chart_gen.create_daily_trend_chart(daily_data)
        assert Path(chart_path).exists()

        # Compute hash
        current_hash = self.compute_image_hash(chart_path)

        # Compare against baseline
        baseline_hash, is_new = self.load_or_create_baseline(
            baseline_dir, 'daily_trend', current_hash
        )

        if is_new:
            pytest.skip(f"Created new baseline for daily_trend: {current_hash}")
        else:
            assert current_hash == baseline_hash, (
                f"Daily trend chart has changed!\n"
                f"Baseline: {baseline_hash}\n"
                f"Current:  {current_hash}\n"
                f"If this change is intentional, delete the baseline file to recreate it:\n"
                f"rm {baseline_dir / 'daily_trend_hash.txt'}"
            )


class TestChartQuality:
    """Tests for chart quality and properties"""

    def test_charts_are_high_resolution(self, tmp_path):
        """Charts should be generated at 300 DPI for quality."""
        from PIL import Image

        chart_gen = ChartGenerator(str(tmp_path))
        chart_path = chart_gen.create_revenue_chart({'North': 1000, 'South': 1500})

        # Open image and check DPI
        img = Image.open(chart_path)
        dpi = img.info.get('dpi', (72, 72))

        # matplotlib default is 100 DPI, but we use 300
        # Use approximate equality due to floating point precision
        assert abs(dpi[0] - 300) < 0.1, f"Chart DPI should be ~300, got {dpi[0]}"

    def test_chart_files_have_reasonable_size(self, tmp_path):
        """Chart files should be between 50KB and 500KB."""
        chart_gen = ChartGenerator(str(tmp_path))
        chart_path = chart_gen.create_revenue_chart({'North': 1000, 'South': 1500})

        file_size = Path(chart_path).stat().st_size

        assert 50_000 < file_size < 500_000, (
            f"Chart file size should be between 50KB and 500KB, got {file_size / 1024:.1f}KB"
        )
