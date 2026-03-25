#!/usr/bin/env python3
"""
Simple import test
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'finance_advisor', 'backend'))

print("Testing imports...")

try:
    from routers.chat import chat_endpoint
    print("✅ Chat router import successful")
except Exception as e:
    print(f"❌ Chat router import failed: {e}")

try:
    from models.chat import ChatRequest
    print("✅ Chat model import successful")
except Exception as e:
    print(f"❌ Chat model import failed: {e}")

print("Import test completed")