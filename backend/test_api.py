#!/usr/bin/env python3
"""
Automated tests for Jobber Bot API endpoints
Run this to verify the backend is working correctly
"""

import json
import sys
from app import app

def test_endpoint(client, endpoint, expected_keys, test_name):
    """Test an endpoint and verify response"""
    print(f"\n✓ Testing {test_name}...")
    response = client.get(endpoint)

    if response.status_code != 200:
        print(f"  ✗ FAIL: Status code {response.status_code}")
        return False

    data = json.loads(response.data)

    for key in expected_keys:
        if key not in data:
            print(f"  ✗ FAIL: Missing key '{key}' in response")
            return False

    print(f"  ✓ PASS: {test_name}")
    return True

def run_tests():
    """Run all API tests"""
    print("=" * 50)
    print("Jobber Bot API Tests")
    print("=" * 50)

    with app.test_client() as client:
        tests_passed = 0
        tests_failed = 0

        # Test 1: Root endpoint
        if test_endpoint(client, '/', ['status', 'message'], 'Root endpoint'):
            tests_passed += 1
        else:
            tests_failed += 1

        # Test 2: Welcome endpoint
        if test_endpoint(client, '/api/welcome', ['message', 'options'], 'Welcome endpoint'):
            tests_passed += 1
        else:
            tests_failed += 1

        # Test 3: Categories endpoint
        if test_endpoint(client, '/api/categories', ['categories'], 'Categories endpoint'):
            tests_passed += 1
        else:
            tests_failed += 1

        # Test 4: Quotes category
        if test_endpoint(client, '/api/category/quotes_work', ['category', 'subcategories'], 'Quotes category'):
            tests_passed += 1
        else:
            tests_failed += 1

        # Test 5: Scheduling category
        if test_endpoint(client, '/api/category/scheduling', ['category', 'subcategories'], 'Scheduling category'):
            tests_passed += 1
        else:
            tests_failed += 1

        # Test 6: Create quote answer
        if test_endpoint(client, '/api/answer/create_quote', ['title', 'answer', 'link'], 'Create quote answer'):
            tests_passed += 1
        else:
            tests_failed += 1

        # Test 7: Automations answer
        if test_endpoint(client, '/api/answer/automations', ['title', 'answer', 'link'], 'Automations answer'):
            tests_passed += 1
        else:
            tests_failed += 1

        # Test 8: Navigate schedule answer
        if test_endpoint(client, '/api/answer/navigate_schedule', ['title', 'answer', 'link'], 'Navigate schedule answer'):
            tests_passed += 1
        else:
            tests_failed += 1

        # Test 9: Invalid category (should 404)
        print(f"\n✓ Testing Invalid category (should 404)...")
        response = client.get('/api/category/invalid')
        if response.status_code == 404:
            print(f"  ✓ PASS: Invalid category returns 404")
            tests_passed += 1
        else:
            print(f"  ✗ FAIL: Expected 404, got {response.status_code}")
            tests_failed += 1

        # Test 10: Invalid answer (should 404)
        print(f"\n✓ Testing Invalid answer (should 404)...")
        response = client.get('/api/answer/invalid')
        if response.status_code == 404:
            print(f"  ✓ PASS: Invalid answer returns 404")
            tests_passed += 1
        else:
            print(f"  ✗ FAIL: Expected 404, got {response.status_code}")
            tests_failed += 1

    # Summary
    print("\n" + "=" * 50)
    print(f"Tests passed: {tests_passed}")
    print(f"Tests failed: {tests_failed}")
    print("=" * 50)

    if tests_failed > 0:
        print("\n❌ Some tests failed!")
        sys.exit(1)
    else:
        print("\n✅ All tests passed!")
        sys.exit(0)

if __name__ == '__main__':
    run_tests()
