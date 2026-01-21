#!/bin/bash

# Start both backend and frontend servers for local development

echo "Starting Jobber Bot servers..."
echo "================================"

# Kill any existing servers on these ports
lsof -ti:5001 | xargs kill -9 2>/dev/null || true
lsof -ti:3000 | xargs kill -9 2>/dev/null || true

# Get script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Start backend
echo "Starting Flask backend on port 5000..."
cd backend && python3 app.py > "$SCRIPT_DIR/backend.log" 2>&1 &
BACKEND_PID=$!
cd "$SCRIPT_DIR"

sleep 2

# Check if backend started
if curl -s http://localhost:5001/api/welcome >/dev/null; then
    echo "✓ Backend started successfully"
else
    echo "✗ Backend failed to start"
    cat backend.log
    exit 1
fi

# Start frontend
echo "Starting Next.js frontend on port 3000..."
cd frontend && npm run dev > "$SCRIPT_DIR/frontend.log" 2>&1 &
FRONTEND_PID=$!
cd "$SCRIPT_DIR"

sleep 3

# Check if frontend started
if curl -s http://localhost:3000 >/dev/null; then
    echo "✓ Frontend started successfully"
else
    echo "✗ Frontend failed to start"
    cat frontend.log
    exit 1
fi

echo ""
echo "================================"
echo "✅ All servers running!"
echo "================================"
echo ""
echo "Frontend: http://localhost:3000"
echo "Backend:  http://localhost:5001"
echo ""
echo "Backend PID: $BACKEND_PID"
echo "Frontend PID: $FRONTEND_PID"
echo ""
echo "To stop servers:"
echo "  kill $BACKEND_PID $FRONTEND_PID"
echo ""
echo "Logs:"
echo "  Backend:  tail -f backend.log"
echo "  Frontend: tail -f frontend.log"
echo ""
