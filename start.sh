#!/bin/bash
# Deployment and testing script for Agentic Honey-Pot

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Run the application
echo "Starting the Agentic Honey-Pot application..."
python app.py