#!/bin/bash

echo "=================================="
echo "SmartEd Training Pipeline"
echo "=================================="

# Activate virtual environment
source venv/bin/activate

# Run the main training script
python main.py

echo ""
echo "=================================="
echo "Training completed!"
echo "=================================="
echo ""
echo "To launch the dashboard, run:"
echo "  source venv/bin/activate"
echo "  streamlit run dashboard.py"
