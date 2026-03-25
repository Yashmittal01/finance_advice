#!/usr/bin/env python3
"""
Test investment advice via HTTP API
"""

import requests
import json

def test_investment_api():
    url = "http://localhost:8000/chat"
    headers = {"Content-Type": "application/json"}

    test_queries = [
        "i have 25k, i want to invest can you suggest me investment plan?",
        "i have 25k, can you suggest me best plan for it?",
        "i have 25k, i want to invest can you suggest me a investment plan"
    ]

    print("="*80)
    print("TESTING INVESTMENT ADVICE VIA API")
    print("="*80)

    for i, query in enumerate(test_queries, 1):
        print(f"\n[TEST {i}] Query: {query}")
        print("-" * 80)

        payload = {
            "session_id": f"test_session_{i}",
            "message": query
        }

        try:
            response = requests.post(url, json=payload, headers=headers, timeout=30)
            response.raise_for_status()

            result = response.json()
            reply = result.get("reply", "")

            print(f"Response: {reply[:300]}..." if len(reply) > 300 else f"Response: {reply}")

            # Check if response contains investment advice
            investment_keywords = ['mutual fund', 'sip', 'portfolio', 'allocation', 'risk', 'diversification', 'fd', 'ppf', 'investment', 'plan']
            has_investment_content = any(keyword.lower() in reply.lower() for keyword in investment_keywords)

            # Check if response mentions blockchain (which would be wrong)
            has_blockchain = 'blockchain' in reply.lower()

            print(f"✓ Contains investment advice: {has_investment_content}")
            print(f"✗ Contains blockchain reference: {has_blockchain}")

            if has_blockchain:
                print("❌ FAIL: Response contains blockchain reference (wrong)")
            elif has_investment_content:
                print("✅ PASS: Response contains proper investment advice")
            else:
                print("⚠️  WARNING: Response may not be detailed enough")

        except requests.exceptions.RequestException as e:
            print(f"❌ ERROR: API request failed: {e}")

        print()

    print("="*80)
    print("API TEST COMPLETED")
    print("="*80)

if __name__ == "__main__":
    test_investment_api()