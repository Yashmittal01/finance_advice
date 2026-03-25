#!/usr/bin/env python3
"""
Test script to verify investment advice responses.
This tests that the chatbot provides proper investment suggestions instead of blockchain responses.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'finance_advisor', 'backend'))

from routers.chat import chat_endpoint
from models.chat import ChatRequest

def test_investment_query():
    """Test that investment queries get proper responses"""

    test_queries = [
        "i have 25k, i want to invest can you suggest me investment plan?",
        "i have 25k, can you suggest me best plan for it?",
        "i have 25k, i want to invest can you suggest me a investment plan"
    ]

    print("="*80)
    print("TESTING INVESTMENT ADVICE RESPONSES")
    print("="*80)

    for i, query in enumerate(test_queries, 1):
        print(f"\n[TEST {i}] Query: {query}")
        print("-" * 80)

        # Create test request
        request = ChatRequest(session_id=f"test_session_{i}", message=query)

        try:
            # Call the chat endpoint
            response = chat_endpoint(request)

            reply = response.reply
            print(f"Response: {reply[:200]}..." if len(reply) > 200 else f"Response: {reply}")

            # Check if response contains investment advice
            investment_keywords = ['mutual fund', 'sip', 'portfolio', 'allocation', 'risk', 'diversification', 'fd', 'ppf']
            has_investment_content = any(keyword in reply.lower() for keyword in investment_keywords)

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

        except Exception as e:
            print(f"❌ ERROR: {e}")

        print()

    print("="*80)
    print("TEST COMPLETED")
    print("="*80)

if __name__ == "__main__":
    test_investment_query()