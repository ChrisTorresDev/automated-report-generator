#!/usr/bin/env python3
"""
Automated Report Generator
===========================

A professional Python automation tool that aggregates data from multiple CSV files,
generates formatted PDF reports with charts, and emails them to stakeholders.

Author: Your Name
License: MIT
"""

import os
import sys
import argparse
import logging
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional
import json

import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle, Paragraph,
    Spacer, PageBreak, Image
)
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders


def configure_logging(log_format: str = 'text', log_level: str = 'INFO'):
    """
    Configure logging with optional JSON format and rotation.

    Args:
        log_format: 'text' or 'json'
        log_level: Logging level ('DEBUG', 'INFO', 'WARNING', 'ERROR')
    """
    from logging.handlers import RotatingFileHandler

    # Create logger
    logger = logging.getLogger(__name__)
    logger.setLevel(getattr(logging, log_level.upper()))

    # Remove existing handlers
    logger.handlers = []

    # File handler with rotation (10MB max, keep 5 backups)
    file_handler = RotatingFileHandler(
        'report_generator.log',
        maxBytes=10*1024*1024,  # 10MB
        backupCount=5
    )

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)

    # Set format based on option
    if log_format == 'json':
        # JSON formatter
        class JSONFormatter(logging.Formatter):
            def format(self, record):
                import json
                log_data = {
                    'timestamp': self.formatTime(record, self.datefmt),
                    'level': record.levelname,
                    'logger': record.name,
                    'message': record.getMessage(),
                    'module': record.module,
                    'function': record.funcName,
                    'line': record.lineno
                }
                if record.exc_info:
                    log_data['exception'] = self.formatException(record.exc_info)
                return json.dumps(log_data)

        formatter = JSONFormatter()
    else:
        # Text formatter
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


# Configure logging (will be reconfigured by CLI args)
logger = configure_logging()


class DataValidator:
    """Validates and cleans data from CSV files."""

    @staticmethod
    def validate_csv_file(filepath: str) -> bool:
        """
        Validate that a CSV file exists and is readable.

        Args:
            filepath: Path to CSV file

        Returns:
            True if valid, False otherwise
        """
        if not os.path.exists(filepath):
            logger.error(f"File not found: {filepath}")
            return False

        if not filepath.endswith('.csv'):
            logger.error(f"Not a CSV file: {filepath}")
            return False

        try:
            pd.read_csv(filepath, nrows=1)
            return True
        except Exception as e:
            logger.error(f"Cannot read CSV file {filepath}: {str(e)}")
            return False

    @staticmethod
    def validate_dataframe(df: pd.DataFrame, required_columns: List[str] = None) -> tuple:
        """
        Validate a pandas DataFrame.

        Args:
            df: DataFrame to validate
            required_columns: List of required column names

        Returns:
            Tuple of (is_valid: bool, error_message: str)
        """
        if df is None or df.empty:
            return False, "DataFrame is empty"

        if required_columns:
            missing_cols = set(required_columns) - set(df.columns)
            if missing_cols:
                return False, f"Missing required columns: {missing_cols}"

        # Check for completely null columns
        null_cols = df.columns[df.isnull().all()].tolist()
        if null_cols:
            logger.warning(f"Columns with all null values: {null_cols}")

        return True, ""

    @staticmethod
    def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
        """
        Clean and prepare DataFrame for reporting.

        Args:
            df: DataFrame to clean

        Returns:
            Cleaned DataFrame
        """
        # Remove completely empty rows
        df = df.dropna(how='all')

        # Strip whitespace from string columns
        string_cols = df.select_dtypes(include=['object']).columns
        for col in string_cols:
            df[col] = df[col].astype(str).str.strip()

        return df

    @staticmethod
    def validate_numeric_column(df: pd.DataFrame, column: str) -> tuple:
        """
        Validate that a column contains only numeric values.

        Args:
            df: DataFrame containing the column
            column: Column name to validate

        Returns:
            Tuple of (is_valid: bool, error_message: str)
        """
        if column not in df.columns:
            return False, f"Column '{column}' not found"

        try:
            pd.to_numeric(df[column], errors='raise')
            return True, ""
        except (ValueError, TypeError) as e:
            non_numeric = df[column][pd.to_numeric(df[column], errors='coerce').isna()].unique()
            return False, f"Column '{column}' contains non-numeric values: {non_numeric[:5]}"

    @staticmethod
    def validate_date_column(df: pd.DataFrame, column: str) -> tuple:
        """
        Validate that a column can be parsed as dates.

        Args:
            df: DataFrame containing the column
            column: Column name to validate

        Returns:
            Tuple of (is_valid: bool, error_message: str)
        """
        if column not in df.columns:
            return False, f"Column '{column}' not found"

        try:
            pd.to_datetime(df[column], errors='raise')
            return True, ""
        except (ValueError, TypeError) as e:
            return False, f"Column '{column}' contains unparseable dates: {str(e)}"

    @staticmethod
    def validate_categorical_column(df: pd.DataFrame, column: str,
                                   expected_values: List[str], case_sensitive: bool = True) -> tuple:
        """
        Validate that a column contains only expected categorical values.

        Args:
            df: DataFrame containing the column
            column: Column name to validate
            expected_values: List of allowed values
            case_sensitive: Whether to enforce case sensitivity (default: True)

        Returns:
            Tuple of (is_valid: bool, error_message: str)
        """
        if column not in df.columns:
            return False, f"Column '{column}' not found"

        actual_values = df[column].dropna().unique()

        if not case_sensitive:
            actual_values_lower = [str(v).lower() for v in actual_values]
            expected_values_lower = [str(v).lower() for v in expected_values]
            unexpected = set(actual_values_lower) - set(expected_values_lower)
        else:
            unexpected = set(actual_values) - set(expected_values)

        if unexpected:
            return False, f"Column '{column}' contains unexpected values: {unexpected}"

        return True, ""

    @staticmethod
    def normalize_categorical_column(df: pd.DataFrame, column: str, method: str = 'lower') -> pd.DataFrame:
        """
        Normalize categorical column values for consistent matching.

        Args:
            df: DataFrame containing the column
            column: Column name to normalize
            method: Normalization method ('lower', 'upper', 'title')

        Returns:
            DataFrame with normalized column
        """
        if column not in df.columns:
            logger.warning(f"Column '{column}' not found, skipping normalization")
            return df

        if method == 'lower':
            df[column] = df[column].astype(str).str.lower()
        elif method == 'upper':
            df[column] = df[column].astype(str).str.upper()
        elif method == 'title':
            df[column] = df[column].astype(str).str.title()
        else:
            logger.warning(f"Unknown normalization method '{method}', skipping")

        return df

    @staticmethod
    def validate_column_range(df: pd.DataFrame, column: str,
                             min_value: float = None, max_value: float = None) -> tuple:
        """
        Validate that numeric column values are within expected range.

        Args:
            df: DataFrame containing the column
            column: Column name to validate
            min_value: Minimum allowed value (optional)
            max_value: Maximum allowed value (optional)

        Returns:
            Tuple of (is_valid: bool, error_message: str)
        """
        if column not in df.columns:
            return False, f"Column '{column}' not found"

        # First check if column is numeric
        is_numeric, msg = DataValidator.validate_numeric_column(df, column)
        if not is_numeric:
            return False, msg

        values = pd.to_numeric(df[column], errors='coerce')

        if min_value is not None and (values < min_value).any():
            below_min = values[values < min_value].count()
            return False, f"Column '{column}' has {below_min} values below minimum {min_value}"

        if max_value is not None and (values > max_value).any():
            above_max = values[values > max_value].count()
            return False, f"Column '{column}' has {above_max} values above maximum {max_value}"

        return True, ""


class DataAggregator:
    """Aggregates data from multiple CSV sources."""

    def __init__(self, data_directory: str):
        """
        Initialize DataAggregator.

        Args:
            data_directory: Path to directory containing CSV files
        """
        self.data_directory = Path(data_directory)
        self.validator = DataValidator()
        self.data_cache = {}

    def load_csv(self, filename: str, required_columns: List[str] = None) -> Optional[pd.DataFrame]:
        """
        Load and validate a CSV file.

        Args:
            filename: Name of CSV file to load
            required_columns: List of required column names

        Returns:
            DataFrame if successful, None otherwise
        """
        filepath = self.data_directory / filename

        if not self.validator.validate_csv_file(str(filepath)):
            return None

        try:
            df = pd.read_csv(filepath)
            df = self.validator.clean_dataframe(df)

            is_valid, error_msg = self.validator.validate_dataframe(df, required_columns)
            if not is_valid:
                logger.error(f"Validation failed for {filename}: {error_msg}")
                return None

            logger.info(f"Successfully loaded {filename}: {len(df)} rows, {len(df.columns)} columns")
            return df

        except Exception as e:
            logger.error(f"Error loading {filename}: {str(e)}")
            return None

    def aggregate_sales_data(self) -> Dict:
        """
        Aggregate sales data and compute metrics.

        Returns:
            Dictionary containing sales metrics
        """
        df = self.load_csv('sales_data.csv', required_columns=['date', 'revenue'])
        if df is None:
            return {}

        try:
            # Convert date column to datetime
            df['date'] = pd.to_datetime(df['date'])

            metrics = {
                'total_revenue': df['revenue'].sum(),
                'avg_daily_revenue': df.groupby('date')['revenue'].sum().mean(),
                'total_quantity': df['quantity'].sum() if 'quantity' in df.columns else 0,
                'revenue_by_region': df.groupby('region')['revenue'].sum().to_dict() if 'region' in df.columns else {},
                'revenue_by_product': df.groupby('product')['revenue'].sum().to_dict() if 'product' in df.columns else {},
                'daily_revenue': df.groupby('date')['revenue'].sum().to_dict(),
                'date_range': f"{df['date'].min().strftime('%Y-%m-%d')} to {df['date'].max().strftime('%Y-%m-%d')}"
            }

            self.data_cache['sales'] = df
            return metrics

        except Exception as e:
            logger.error(f"Error aggregating sales data: {str(e)}")
            return {}

    def aggregate_customer_data(self) -> Dict:
        """
        Aggregate customer data and compute metrics.

        Returns:
            Dictionary containing customer metrics
        """
        df = self.load_csv('customer_data.csv', required_columns=['date'])
        if df is None:
            return {}

        try:
            df['date'] = pd.to_datetime(df['date'])

            metrics = {
                'total_new_customers': df['new_customers'].sum() if 'new_customers' in df.columns else 0,
                'total_returning_customers': df['returning_customers'].sum() if 'returning_customers' in df.columns else 0,
                'total_orders': df['total_orders'].sum() if 'total_orders' in df.columns else 0,
                'avg_daily_orders': df['total_orders'].mean() if 'total_orders' in df.columns else 0,
            }

            self.data_cache['customers'] = df
            return metrics

        except Exception as e:
            logger.error(f"Error aggregating customer data: {str(e)}")
            return {}

    def aggregate_inventory_data(self) -> Dict:
        """
        Aggregate inventory data and identify issues.

        Returns:
            Dictionary containing inventory metrics
        """
        df = self.load_csv('inventory_data.csv')
        if df is None:
            return {}

        try:
            metrics = {
                'total_stock': df['stock_level'].sum() if 'stock_level' in df.columns else 0,
                'low_stock_items': len(df[df['status'] == 'LOW']) if 'status' in df.columns else 0,
                'stock_by_product': df.groupby('product')['stock_level'].sum().to_dict() if 'product' in df.columns else {},
                'low_stock_details': df[df['status'] == 'LOW'][['product', 'warehouse', 'stock_level']].to_dict('records') if 'status' in df.columns else []
            }

            self.data_cache['inventory'] = df
            return metrics

        except Exception as e:
            logger.error(f"Error aggregating inventory data: {str(e)}")
            return {}


class ChartGenerator:
    """Generates charts for the report."""

    def __init__(self, output_dir: str):
        """
        Initialize ChartGenerator.

        Args:
            output_dir: Directory to save chart images
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def create_revenue_chart(self, revenue_by_region: Dict, filename: str = 'revenue_by_region.png') -> str:
        """
        Create bar chart of revenue by region.

        Args:
            revenue_by_region: Dictionary of region -> revenue
            filename: Output filename

        Returns:
            Path to saved chart
        """
        try:
            fig, ax = plt.subplots(figsize=(8, 5))

            regions = list(revenue_by_region.keys())
            revenues = list(revenue_by_region.values())

            bars = ax.bar(regions, revenues, color='#2E86AB')
            ax.set_xlabel('Region', fontsize=12)
            ax.set_ylabel('Revenue ($)', fontsize=12)
            ax.set_title('Revenue by Region', fontsize=14, fontweight='bold')

            # Add value labels on bars
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'${height:,.0f}',
                       ha='center', va='bottom', fontsize=10)

            plt.tight_layout()
            output_path = self.output_dir / filename
            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            plt.close()

            logger.info(f"Created chart: {output_path}")
            return str(output_path)

        except Exception as e:
            logger.error(f"Error creating revenue chart: {str(e)}")
            return ""

    def create_product_chart(self, revenue_by_product: Dict, filename: str = 'revenue_by_product.png') -> str:
        """
        Create pie chart of revenue by product.

        Args:
            revenue_by_product: Dictionary of product -> revenue
            filename: Output filename

        Returns:
            Path to saved chart
        """
        try:
            fig, ax = plt.subplots(figsize=(8, 6))

            products = list(revenue_by_product.keys())
            revenues = list(revenue_by_product.values())

            colors_list = ['#A23B72', '#F18F01', '#C73E1D']
            explode = [0.05] * len(products)

            wedges, texts, autotexts = ax.pie(
                revenues,
                labels=products,
                autopct='%1.1f%%',
                startangle=90,
                colors=colors_list[:len(products)],
                explode=explode
            )

            # Enhance text
            for text in texts:
                text.set_fontsize(11)
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontsize(10)
                autotext.set_fontweight('bold')

            ax.set_title('Revenue Distribution by Product', fontsize=14, fontweight='bold')

            plt.tight_layout()
            output_path = self.output_dir / filename
            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            plt.close()

            logger.info(f"Created chart: {output_path}")
            return str(output_path)

        except Exception as e:
            logger.error(f"Error creating product chart: {str(e)}")
            return ""

    def create_daily_trend_chart(self, daily_revenue: Dict, filename: str = 'daily_trend.png') -> str:
        """
        Create line chart of daily revenue trend.

        Args:
            daily_revenue: Dictionary of date -> revenue
            filename: Output filename

        Returns:
            Path to saved chart
        """
        try:
            fig, ax = plt.subplots(figsize=(10, 5))

            # Convert dates and sort - handle both datetime and string keys
            date_revenue_pairs = []
            for date_key, revenue in daily_revenue.items():
                if isinstance(date_key, str):
                    date_obj = pd.to_datetime(date_key)
                else:
                    date_obj = date_key
                date_revenue_pairs.append((date_obj, revenue))

            sorted_data = sorted(date_revenue_pairs)
            dates, revenues = zip(*sorted_data)

            ax.plot(dates, revenues, marker='o', linewidth=2, markersize=8, color='#2E86AB')
            ax.fill_between(dates, revenues, alpha=0.3, color='#2E86AB')

            ax.set_xlabel('Date', fontsize=12)
            ax.set_ylabel('Revenue ($)', fontsize=12)
            ax.set_title('Daily Revenue Trend', fontsize=14, fontweight='bold')
            ax.grid(True, alpha=0.3)

            # Rotate date labels
            plt.xticks(rotation=45, ha='right')

            plt.tight_layout()
            output_path = self.output_dir / filename
            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            plt.close()

            logger.info(f"Created chart: {output_path}")
            return str(output_path)

        except Exception as e:
            logger.error(f"Error creating daily trend chart: {str(e)}")
            return ""


class PDFReportGenerator:
    """Generates professional PDF reports."""

    def __init__(self, output_path: str):
        """
        Initialize PDFReportGenerator.

        Args:
            output_path: Path for output PDF file
        """
        self.output_path = output_path
        self.doc = SimpleDocTemplate(
            output_path,
            pagesize=letter,
            rightMargin=0.75*inch,
            leftMargin=0.75*inch,
            topMargin=0.75*inch,
            bottomMargin=0.75*inch
        )
        self.styles = getSampleStyleSheet()
        self.story = []

        # Custom styles
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#2E86AB'),
            spaceAfter=30,
            alignment=TA_CENTER
        ))

        self.styles.add(ParagraphStyle(
            name='SectionHeader',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#2E86AB'),
            spaceAfter=12,
            spaceBefore=12
        ))

    def add_title(self, title: str, subtitle: str = ""):
        """Add title to report."""
        self.story.append(Paragraph(title, self.styles['CustomTitle']))
        if subtitle:
            self.story.append(Paragraph(subtitle, self.styles['Normal']))
        self.story.append(Spacer(1, 0.2*inch))

    def add_section_header(self, text: str):
        """Add section header to report."""
        self.story.append(Spacer(1, 0.2*inch))
        self.story.append(Paragraph(text, self.styles['SectionHeader']))
        self.story.append(Spacer(1, 0.1*inch))

    def add_paragraph(self, text: str):
        """Add paragraph to report."""
        self.story.append(Paragraph(text, self.styles['Normal']))
        self.story.append(Spacer(1, 0.1*inch))

    def add_metrics_table(self, metrics: Dict, title: str = "Key Metrics"):
        """Add metrics table to report."""
        self.add_section_header(title)

        # Prepare table data
        data = [['Metric', 'Value']]
        for key, value in metrics.items():
            # Format the key (convert underscore to space and title case)
            formatted_key = key.replace('_', ' ').title()

            # Format the value
            if isinstance(value, float):
                formatted_value = f"${value:,.2f}" if 'revenue' in key or 'revenue' in title.lower() else f"{value:,.2f}"
            elif isinstance(value, (int, int)):
                formatted_value = f"${value:,}" if 'revenue' in key or 'revenue' in title.lower() else f"{value:,}"
            elif isinstance(value, dict):
                continue  # Skip nested dictionaries
            else:
                formatted_value = str(value)

            data.append([formatted_key, formatted_value])

        # Create table
        table = Table(data, colWidths=[3.5*inch, 2.5*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2E86AB')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
        ]))

        self.story.append(table)
        self.story.append(Spacer(1, 0.2*inch))

    def add_image(self, image_path: str, width: float = 5*inch, height: float = None):
        """Add image to report with automatic height scaling."""
        if os.path.exists(image_path):
            # Create image with width constraint and maintain aspect ratio
            img = Image(image_path, width=width)
            # Limit height to prevent overflow
            if img.drawHeight > 4*inch:
                img.drawHeight = 4*inch
                # Recalculate width to maintain aspect ratio
                aspect = img.imageWidth / float(img.imageHeight)
                img.drawWidth = img.drawHeight * aspect
            self.story.append(img)
            self.story.append(Spacer(1, 0.15*inch))
        else:
            logger.warning(f"Image not found: {image_path}")

    def add_alert_table(self, items: List[Dict], title: str = "Alerts"):
        """Add alert/warning table to report."""
        if not items:
            return

        self.add_section_header(title)

        # Get all unique keys from items
        if items:
            headers = list(items[0].keys())
            data = [headers]
            for item in items:
                row = [str(item.get(h, '')) for h in headers]
                data.append(row)

            # Create table
            col_width = 6*inch / len(headers)
            table = Table(data, colWidths=[col_width] * len(headers))
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#C73E1D')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 11),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.lightpink),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 9),
            ]))

            self.story.append(table)
            self.story.append(Spacer(1, 0.2*inch))

    def build(self):
        """Generate the PDF file."""
        try:
            self.doc.build(self.story)
            logger.info(f"PDF report generated: {self.output_path}")
            return True
        except Exception as e:
            logger.error(f"Error building PDF: {str(e)}")
            return False


class EmailSender:
    """Sends emails with attachments."""

    def __init__(self, config_path: str = 'email_config.json'):
        """
        Initialize EmailSender.

        Args:
            config_path: Path to email configuration file
        """
        self.config = self.load_config(config_path)
        self.validation_errors = []

    @staticmethod
    def validate_email_address(email: str) -> bool:
        """
        Validate email address format.

        Args:
            email: Email address to validate

        Returns:
            True if valid format, False otherwise
        """
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email.strip()) is not None

    def validate_config(self) -> tuple:
        """
        Validate email configuration with helpful error messages.

        Returns:
            Tuple of (is_valid: bool, error_messages: list)
        """
        errors = []

        # Validate sender email
        if not self.config.get('sender_email'):
            errors.append(
                "❌ Sender email not configured.\n"
                "   Fix: Set SENDER_EMAIL environment variable or add to email_config.json:\n"
                '   {"sender_email": "your-email@example.com"}'
            )
        elif not self.validate_email_address(self.config['sender_email']):
            errors.append(
                f"❌ Invalid sender email format: {self.config['sender_email']}\n"
                "   Fix: Use format like 'name@example.com'"
            )

        # Validate sender password
        if not self.config.get('sender_password'):
            errors.append(
                "❌ Sender password not configured.\n"
                "   Fix: Set SENDER_PASSWORD environment variable or add to email_config.json.\n"
                "   Note: For Gmail, use an App Password (not your account password):\n"
                "   https://support.google.com/accounts/answer/185833"
            )

        # Validate recipient emails
        if not self.config.get('recipient_emails') or not self.config['recipient_emails'][0]:
            errors.append(
                "❌ No recipient emails configured.\n"
                "   Fix: Set RECIPIENT_EMAILS environment variable (comma-separated) or\n"
                '   add to email_config.json: {"recipient_emails": ["recipient@example.com"]}'
            )
        else:
            # Validate each recipient email format
            invalid_recipients = [
                email for email in self.config['recipient_emails']
                if not self.validate_email_address(email)
            ]
            if invalid_recipients:
                errors.append(
                    f"❌ Invalid recipient email format: {', '.join(invalid_recipients)}\n"
                    "   Fix: Use format like 'name@example.com'"
                )

        # Validate SMTP server
        if not self.config.get('smtp_server'):
            errors.append(
                "❌ SMTP server not configured.\n"
                "   Fix: Set SMTP_SERVER environment variable (default: smtp.gmail.com)"
            )

        # Validate SMTP port
        smtp_port = self.config.get('smtp_port')
        if smtp_port:
            if not isinstance(smtp_port, int) or smtp_port < 1 or smtp_port > 65535:
                errors.append(
                    f"❌ Invalid SMTP port: {smtp_port}\n"
                    "   Fix: Common ports are 587 (TLS), 465 (SSL), or 25 (plain)"
                )
        else:
            errors.append(
                "❌ SMTP port not configured.\n"
                "   Fix: Set SMTP_PORT environment variable (default: 587 for TLS)"
            )

        return len(errors) == 0, errors

    def load_config(self, config_path: str) -> Dict:
        """
        Load email configuration from JSON file or environment variables.

        Args:
            config_path: Path to configuration file

        Returns:
            Configuration dictionary
        """
        # Try to load from file
        if os.path.exists(config_path):
            try:
                with open(config_path, 'r') as f:
                    config = json.load(f)
                logger.info(f"Loaded email configuration from {config_path}")
                return config
            except Exception as e:
                logger.warning(f"Error loading config file: {str(e)}")

        # Fall back to environment variables
        config = {
            'smtp_server': os.getenv('SMTP_SERVER', 'smtp.gmail.com'),
            'smtp_port': int(os.getenv('SMTP_PORT', '587')),
            'sender_email': os.getenv('SENDER_EMAIL', ''),
            'sender_password': os.getenv('SENDER_PASSWORD', ''),
            'recipient_emails': os.getenv('RECIPIENT_EMAILS', '').split(',')
        }

        return config

    def send_report(self, pdf_path: str, subject: str = None, body: str = None) -> bool:
        """
        Send PDF report via email.

        Args:
            pdf_path: Path to PDF file to send
            subject: Email subject line
            body: Email body text

        Returns:
            True if successful, False otherwise
        """
        # Validate configuration with helpful error messages
        is_valid, errors = self.validate_config()
        if not is_valid:
            logger.error("Email configuration validation failed:\n")
            for error in errors:
                logger.error(error)
            return False

        # Validate PDF file exists
        if not os.path.exists(pdf_path):
            logger.error(f"❌ PDF file not found: {pdf_path}\n   Fix: Ensure report generation completed successfully before sending email.")
            return False

        try:
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.config['sender_email']
            msg['To'] = ', '.join(self.config['recipient_emails'])
            msg['Subject'] = subject or f"Automated Report - {datetime.now().strftime('%Y-%m-%d')}"

            # Email body
            default_body = f"""
            <html>
              <body>
                <h2>Automated Report</h2>
                <p>Please find attached the automated report generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}.</p>
                <p>This report was generated automatically by the Report Generator tool.</p>
                <hr>
                <p style="color: #888; font-size: 12px;">
                  This is an automated message. Please do not reply to this email.
                </p>
              </body>
            </html>
            """
            msg.attach(MIMEText(body or default_body, 'html'))

            # Attach PDF
            with open(pdf_path, 'rb') as f:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(f.read())
                encoders.encode_base64(part)
                part.add_header(
                    'Content-Disposition',
                    f'attachment; filename= {os.path.basename(pdf_path)}'
                )
                msg.attach(part)

            # Send email
            logger.info(f"Connecting to SMTP server: {self.config['smtp_server']}:{self.config['smtp_port']}")
            with smtplib.SMTP(self.config['smtp_server'], self.config['smtp_port']) as server:
                server.starttls()
                server.login(self.config['sender_email'], self.config['sender_password'])
                server.send_message(msg)

            logger.info(f"Email sent successfully to {len(self.config['recipient_emails'])} recipient(s)")
            return True

        except smtplib.SMTPAuthenticationError:
            logger.error("SMTP authentication failed. Please check your email and password.")
            return False
        except Exception as e:
            logger.error(f"Error sending email: {str(e)}")
            return False


def generate_report(data_dir: str, output_dir: str, send_email: bool = False) -> bool:
    """
    Main function to generate the complete report.

    Args:
        data_dir: Directory containing CSV data files
        output_dir: Directory for output files
        send_email: Whether to send report via email

    Returns:
        True if successful, False otherwise
    """
    try:
        logger.info("=" * 60)
        logger.info("AUTOMATED REPORT GENERATION STARTED")
        logger.info("=" * 60)

        # Create output directory
        Path(output_dir).mkdir(parents=True, exist_ok=True)

        # Step 1: Aggregate data
        logger.info("Step 1: Aggregating data from CSV files...")
        aggregator = DataAggregator(data_dir)

        sales_metrics = aggregator.aggregate_sales_data()
        customer_metrics = aggregator.aggregate_customer_data()
        inventory_metrics = aggregator.aggregate_inventory_data()

        if not sales_metrics:
            logger.error("Failed to aggregate sales data. Aborting report generation.")
            return False

        # Step 2: Generate charts
        logger.info("Step 2: Generating charts...")
        chart_gen = ChartGenerator(output_dir)

        chart_paths = {}
        if sales_metrics.get('revenue_by_region'):
            chart_paths['revenue_region'] = chart_gen.create_revenue_chart(
                sales_metrics['revenue_by_region']
            )

        if sales_metrics.get('revenue_by_product'):
            chart_paths['revenue_product'] = chart_gen.create_product_chart(
                sales_metrics['revenue_by_product']
            )

        if sales_metrics.get('daily_revenue'):
            chart_paths['daily_trend'] = chart_gen.create_daily_trend_chart(
                sales_metrics['daily_revenue']
            )

        # Step 3: Generate PDF report
        logger.info("Step 3: Generating PDF report...")
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        pdf_path = os.path.join(output_dir, f'business_report_{timestamp}.pdf')

        pdf = PDFReportGenerator(pdf_path)

        # Add title
        pdf.add_title(
            "Business Operations Report",
            f"Generated on {datetime.now().strftime('%B %d, %Y at %I:%M %p')}"
        )

        # Executive Summary
        pdf.add_section_header("Executive Summary")
        pdf.add_paragraph(
            f"This report covers the period from {sales_metrics.get('date_range', 'N/A')}. "
            f"Total revenue for the period was ${sales_metrics.get('total_revenue', 0):,.2f} "
            f"with an average daily revenue of ${sales_metrics.get('avg_daily_revenue', 0):,.2f}."
        )

        # Sales Metrics
        sales_display = {
            'total_revenue': sales_metrics.get('total_revenue', 0),
            'avg_daily_revenue': sales_metrics.get('avg_daily_revenue', 0),
            'total_quantity': sales_metrics.get('total_quantity', 0),
            'reporting_period': sales_metrics.get('date_range', 'N/A')
        }
        pdf.add_metrics_table(sales_display, "Sales Performance")

        # Add revenue by region chart
        if chart_paths.get('revenue_region'):
            pdf.add_image(chart_paths['revenue_region'])

        # Add revenue by product chart
        if chart_paths.get('revenue_product'):
            pdf.add_image(chart_paths['revenue_product'])

        # Add daily trend chart
        if chart_paths.get('daily_trend'):
            pdf.add_image(chart_paths['daily_trend'])

        # Customer Metrics
        if customer_metrics:
            pdf.add_metrics_table(customer_metrics, "Customer Metrics")

        # Inventory Status
        if inventory_metrics:
            inventory_display = {
                'total_stock_units': inventory_metrics.get('total_stock', 0),
                'low_stock_items': inventory_metrics.get('low_stock_items', 0)
            }
            pdf.add_metrics_table(inventory_display, "Inventory Status")

            # Add low stock alerts
            if inventory_metrics.get('low_stock_details'):
                pdf.add_alert_table(
                    inventory_metrics['low_stock_details'],
                    "Low Stock Alerts - Immediate Attention Required"
                )

        # Build PDF
        if not pdf.build():
            logger.error("Failed to build PDF report")
            return False

        logger.info(f"PDF report saved to: {pdf_path}")

        # Step 4: Send email (optional)
        if send_email:
            logger.info("Step 4: Sending email...")
            email_sender = EmailSender()
            success = email_sender.send_report(
                pdf_path,
                subject=f"Business Operations Report - {datetime.now().strftime('%Y-%m-%d')}",
            )

            if not success:
                logger.warning("Email sending failed, but PDF was generated successfully")

        logger.info("=" * 60)
        logger.info("REPORT GENERATION COMPLETED SUCCESSFULLY")
        logger.info(f"Output location: {pdf_path}")
        logger.info("=" * 60)

        return True

    except Exception as e:
        logger.error(f"Fatal error in report generation: {str(e)}")
        import traceback
        logger.error(traceback.format_exc())
        return False


def main():
    """Main entry point for CLI."""
    parser = argparse.ArgumentParser(
        description='Automated Report Generator - Generate professional reports from CSV data',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate report from sample data
  python report_generator.py

  # Generate report and send via email
  python report_generator.py --email

  # Use custom data directory
  python report_generator.py --data-dir /path/to/csv/files

  # Specify custom output directory
  python report_generator.py --output-dir /path/to/output
        """
    )

    parser.add_argument(
        '--data-dir',
        default='sample_data',
        help='Directory containing CSV data files (default: sample_data)'
    )

    parser.add_argument(
        '--output-dir',
        default='output',
        help='Directory for output files (default: output)'
    )

    parser.add_argument(
        '--email',
        action='store_true',
        help='Send report via email after generation'
    )

    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Enable verbose logging'
    )

    parser.add_argument(
        '--log-format',
        choices=['text', 'json'],
        default='text',
        help='Log output format: text (default) or json for structured logging'
    )

    args = parser.parse_args()

    # Reconfigure logging based on CLI args
    global logger
    log_level = 'DEBUG' if args.verbose else 'INFO'
    logger = configure_logging(log_format=args.log_format, log_level=log_level)

    # Run report generation
    success = generate_report(
        data_dir=args.data_dir,
        output_dir=args.output_dir,
        send_email=args.email
    )

    # Exit with appropriate code
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
