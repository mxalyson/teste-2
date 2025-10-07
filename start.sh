#!/bin/bash

echo "Starting Bybit Trading Bot..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

# Check if config file exists
if [ ! -f "config/config.json" ]; then
    echo "Error: config.json not found. Please copy config.example.json to config.json and configure it."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Run the bot
echo "Starting the trading bot..."
python src/runner.py