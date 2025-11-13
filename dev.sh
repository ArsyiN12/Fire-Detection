#!/bin/bash

# Development script - runs backend and frontend concurrently

set -e

echo "🔥 Fire Detection System - Development Mode"
echo "Starting backend and frontend..."

# Create logs directory if it doesn't exist
mkdir -p logs

# Start backend in background
echo "📡 Starting backend on port 5000..."
cd backend
npm run dev > ../logs/backend.log 2>&1 &
BACKEND_PID=$!
echo "Backend PID: $BACKEND_PID"
cd ..

# Start frontend in background
echo "🎨 Starting frontend on port 3000..."
cd frontend
npm start > ../logs/frontend.log 2>&1 &
FRONTEND_PID=$!
echo "Frontend PID: $FRONTEND_PID"
cd ..

# Function to handle cleanup on script exit
cleanup() {
    echo ""
    echo "🛑 Shutting down..."
    kill $BACKEND_PID 2>/dev/null || true
    kill $FRONTEND_PID 2>/dev/null || true
    echo "✅ Services stopped."
    exit 0
}

# Trap Ctrl+C to cleanup
trap cleanup SIGINT SIGTERM

echo ""
echo "✅ Both services are running!"
echo "   Backend:  http://localhost:5000"
echo "   Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop both services."
echo ""

# Wait for both processes
wait