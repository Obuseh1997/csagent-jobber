#!/bin/bash

# Comprehensive test script for Jobber Bot
# Tests backend API, frontend build, and integration

echo "===================================="
echo "Jobber Bot - Automated Test Suite"
echo "===================================="

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Test counter
TESTS_PASSED=0
TESTS_FAILED=0

print_success() {
    echo -e "${GREEN}✓ PASS:${NC} $1"
    ((TESTS_PASSED++))
}

print_fail() {
    echo -e "${RED}✗ FAIL:${NC} $1"
    ((TESTS_FAILED++))
}

print_info() {
    echo -e "${YELLOW}ℹ INFO:${NC} $1"
}

# Test 1: Check if backend files exist
echo ""
echo "Test 1: Backend files exist"
if [ -f "backend/app.py" ] && [ -f "backend/data/conversation_tree.json" ]; then
    print_success "Backend files exist"
else
    print_fail "Backend files missing"
fi

# Test 2: Check if frontend files exist
echo ""
echo "Test 2: Frontend files exist"
if [ -f "frontend/package.json" ] && [ -f "frontend/app/page.tsx" ]; then
    print_success "Frontend files exist"
else
    print_fail "Frontend files missing"
fi

# Test 3: Validate conversation tree JSON
echo ""
echo "Test 3: Validate conversation tree JSON"
if python3 -c "import json; json.load(open('backend/data/conversation_tree.json'))" 2>/dev/null; then
    print_success "conversation_tree.json is valid JSON"
else
    print_fail "conversation_tree.json is invalid JSON"
fi

# Test 4: Run backend unit tests
echo ""
echo "Test 4: Backend API unit tests"
cd backend
if python3 test_api.py >/dev/null 2>&1; then
    print_success "All backend API tests passed"
else
    print_fail "Backend API tests failed"
fi
cd ..

# Test 5: Check if Flask dependencies are installed
echo ""
echo "Test 5: Flask dependencies"
if python3 -c "import flask, flask_cors" 2>/dev/null; then
    print_success "Flask dependencies installed"
else
    print_fail "Flask dependencies missing (run: pip install -r backend/requirements.txt)"
fi

# Test 6: Check if Node modules are installed
echo ""
echo "Test 6: Node modules"
if [ -d "frontend/node_modules" ]; then
    print_success "Node modules installed"
else
    print_info "Node modules not installed (run: cd frontend && npm install)"
fi

# Test 7: Start backend and test endpoints
echo ""
echo "Test 7: Backend API integration test"
cd backend
python3 app.py >/dev/null 2>&1 &
BACKEND_PID=$!
cd ..
sleep 2

# Test welcome endpoint
if curl -s http://localhost:5000/api/welcome | grep -q "Jobber Bot"; then
    print_success "Backend API is responding"
else
    print_fail "Backend API not responding"
fi

# Kill backend
kill $BACKEND_PID 2>/dev/null || true

# Test 8: Check logo file
echo ""
echo "Test 8: Logo file exists"
if [ -f "frontend/public/logo.png" ]; then
    print_success "Logo file exists"
else
    print_fail "Logo file missing"
fi

# Test 9: Check environment file
echo ""
echo "Test 9: Environment configuration"
if [ -f "frontend/.env.local" ]; then
    print_success "Environment file exists"
else
    print_info "No .env.local file (will use defaults)"
fi

# Summary
echo ""
echo "===================================="
echo "Test Summary"
echo "===================================="
echo -e "${GREEN}Passed: $TESTS_PASSED${NC}"
echo -e "${RED}Failed: $TESTS_FAILED${NC}"
echo "===================================="

if [ $TESTS_FAILED -gt 0 ]; then
    echo -e "${RED}❌ Some tests failed!${NC}"
    exit 1
else
    echo -e "${GREEN}✅ All tests passed!${NC}"
    exit 0
fi
