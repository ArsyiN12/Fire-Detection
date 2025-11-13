#!/bin/bash

# Start script for fire-detection project
# This script initializes and starts the application

set -e

echo "🔥 Fire Detection System - Starting..."

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Please create .env file with required variables."
    exit 1
fi

# Install dependencies if node_modules doesn't exist
if [ ! -d "backend/node_modules" ]; then
    echo "📦 Installing backend dependencies..."
    cd backend
    npm install
    cd ..
fi

if [ ! -d "frontend/node_modules" ]; then
    echo "📦 Installing frontend dependencies..."
    cd frontend
    npm install
    cd ..
fi

# Run dev script
echo "🚀 Starting development environment..."
bash dev.sh