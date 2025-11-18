#!/bin/bash
# Automated integration test script
# Runs report generator with sample data and captures all artifacts

set -e  # Exit on error

echo "=========================================="
echo "Automated Integration Test"
echo "=========================================="
echo ""

# Setup
TEST_OUTPUT_DIR="test_output_$(date +%Y%m%d_%H%M%S)"
mkdir -p "$TEST_OUTPUT_DIR"

echo "✓ Created test output directory: $TEST_OUTPUT_DIR"
echo ""

# Run report generator
echo "Running report generator with sample data..."
python3 report_generator.py \
    --data-dir sample_data \
    --output-dir "$TEST_OUTPUT_DIR" \
    --verbose 2>&1 | tee "$TEST_OUTPUT_DIR/execution.log"

echo ""
echo "=========================================="
echo "Integration Test Results"
echo "=========================================="
echo ""

# Verify artifacts
echo "Checking artifacts..."

if [ -f "$TEST_OUTPUT_DIR"/business_report_*.pdf ]; then
    PDF_FILE=$(ls "$TEST_OUTPUT_DIR"/business_report_*.pdf)
    PDF_SIZE=$(du -h "$PDF_FILE" | cut -f1)
    echo "✓ PDF generated: $(basename "$PDF_FILE") (${PDF_SIZE})"
else
    echo "❌ PDF not generated"
    exit 1
fi

if [ -f "$TEST_OUTPUT_DIR/revenue_by_region.png" ]; then
    CHART_SIZE=$(du -h "$TEST_OUTPUT_DIR/revenue_by_region.png" | cut -f1)
    echo "✓ Chart 1: revenue_by_region.png (${CHART_SIZE})"
else
    echo "❌ Chart 1 missing"
    exit 1
fi

if [ -f "$TEST_OUTPUT_DIR/revenue_by_product.png" ]; then
    CHART_SIZE=$(du -h "$TEST_OUTPUT_DIR/revenue_by_product.png" | cut -f1)
    echo "✓ Chart 2: revenue_by_product.png (${CHART_SIZE})"
else
    echo "❌ Chart 2 missing"
    exit 1
fi

if [ -f "$TEST_OUTPUT_DIR/daily_trend.png" ]; then
    CHART_SIZE=$(du -h "$TEST_OUTPUT_DIR/daily_trend.png" | cut -f1)
    echo "✓ Chart 3: daily_trend.png (${CHART_SIZE})"
else
    echo "❌ Chart 3 missing"
    exit 1
fi

if [ -f report_generator.log ]; then
    LOG_LINES=$(wc -l < report_generator.log)
    echo "✓ Application log: report_generator.log (${LOG_LINES} lines)"
fi

if [ -f "$TEST_OUTPUT_DIR/execution.log" ]; then
    EXEC_LINES=$(wc -l < "$TEST_OUTPUT_DIR/execution.log")
    echo "✓ Execution log: execution.log (${EXEC_LINES} lines)"
fi

echo ""
echo "=========================================="
echo "Artifact Summary"
echo "=========================================="
ls -lh "$TEST_OUTPUT_DIR"

echo ""
echo "=========================================="
echo "✓ Integration test PASSED"
echo "=========================================="
echo ""
echo "Artifacts saved to: $TEST_OUTPUT_DIR"
echo ""
