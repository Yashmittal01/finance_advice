#!/usr/bin/env python3
"""
Test script to verify currency conversion tool integration with chatbot.
This demonstrates how the tool workflow works.
"""

import sys
import json
from pathlib import Path

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent))

from finance_advisor.backend.tools.currency_convertor import convert_currency_amount
from finance_advisor.backend.mcp.server import currency_tool, get_mcp_schema, call_mcp_tool

def test_currency_tool_direct():
    """Test the currency converter tool directly"""
    print("\n" + "="*60)
    print("TEST 1: Direct Currency Converter Tool")
    print("="*60)
    
    result = convert_currency_amount("USD", "INR", 100)
    print(f"\nConverting 100 USD to INR:")
    print(json.dumps(result, indent=2))
    
    result = convert_currency_amount("EUR", "USD", 50)
    print(f"\nConverting 50 EUR to USD:")
    print(json.dumps(result, indent=2))


def test_mcp_currency_tool():
    """Test the MCP wrapped currency tool"""
    print("\n" + "="*60)
    print("TEST 2: MCP Wrapped Currency Tool")
    print("="*60)
    
    result = currency_tool("GBP", "INR", 1000)
    print(f"\nConverting 1000 GBP to INR (via MCP):")
    print(json.dumps(result, indent=2))


def test_mcp_schema():
    """Test that currency tool is in the MCP schema"""
    print("\n" + "="*60)
    print("TEST 3: MCP Tools Schema")
    print("="*60)
    
    tools = get_mcp_schema()
    print(f"\nTotal tools available: {len(tools)}\n")
    
    for tool in tools:
        tool_name = tool["function"]["name"]
        tool_desc = tool["function"]["description"]
        print(f"  ✓ {tool_name}: {tool_desc}")
        
        if tool_name == "currency_tool":
            print("\n  Currency Tool Details:")
            print(f"    Parameters: {list(tool['function']['parameters'].get('properties', {}).keys())}")


def test_invalid_currency():
    """Test error handling for invalid currencies"""
    print("\n" + "="*60)
    print("TEST 4: Error Handling")
    print("="*60)
    
    result = convert_currency_amount("XYZ", "ABC", 100)
    print(f"\nTrying invalid currency codes (XYZ -> ABC):")
    print(json.dumps(result, indent=2))
    
    result = convert_currency_amount("USD", "INR", -50)
    print(f"\nTrying negative amount:")
    print(json.dumps(result, indent=2))


def test_cache():
    """Test caching mechanism"""
    print("\n" + "="*60)
    print("TEST 5: Caching Mechanism")
    print("="*60)
    
    # First call (should hit API)
    result1 = convert_currency_amount("CHF", "USD", 100)
    print(f"\nFirst call - Hitting API:")
    print(f"  From Cache: {result1.get('from_cache', 'N/A')}")
    print(f"  Result: {result1.get('formatted_result', 'N/A')}")
    
    # Second call (should use cache)
    result2 = convert_currency_amount("CHF", "USD", 100)
    print(f"\nSecond call - Using Cache:")
    print(f"  From Cache: {result2.get('from_cache', 'N/A')}")
    print(f"  Result: {result2.get('formatted_result', 'N/A')}")


if __name__ == "__main__":
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " CURRENCY CONVERSION TOOL - INTEGRATION TEST ".center(58) + "║")
    print("╚" + "="*58 + "╝")
    
    try:
        test_currency_tool_direct()
        test_mcp_currency_tool()
        test_mcp_schema()
        test_invalid_currency()
        test_cache()
        
        print("\n" + "="*60)
        print("✓ All tests completed successfully!")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n✗ Error during testing: {e}")
        import traceback
        traceback.print_exc()
