#!/usr/bin/env python3
"""
Debug test script for the ChatGPT chatbot.
This script helps you debug the chatbot functionality step by step.
"""

import sys
import os
from chatbot import Chatbot
from config import Config

def test_config():
    """Test configuration loading."""
    print("🔧 Testing Configuration...")
    try:
        print(f"API Key: {Config.OPENAI_API_KEY[:10]}...")
        print(f"Model: {Config.OPENAI_MODEL}")
        print(f"Temperature: {Config.TEMPERATURE}")
        print(f"Max Tokens: {Config.MAX_TOKENS}")
        print("✅ Configuration loaded successfully!")
        return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False

def test_chatbot_initialization():
    """Test chatbot initialization."""
    print("\n🤖 Testing Chatbot Initialization...")
    try:
        chatbot = Chatbot()
        print("✅ Chatbot initialized successfully!")
        return chatbot
    except Exception as e:
        print(f"❌ Chatbot initialization error: {e}")
        return None

def test_simple_conversation(chatbot):
    """Test a simple conversation."""
    print("\n💬 Testing Simple Conversation...")
    try:
        # Test message
        test_message = "Hello, how are you?"
        print(f"Sending: {test_message}")
        
        # Get response
        response = chatbot.get_response(test_message)
        print(f"Response: {response}")
        
        # Check conversation history
        summary = chatbot.get_conversation_summary()
        print(f"Conversation summary: {summary}")
        
        print("✅ Simple conversation test passed!")
        return True
    except Exception as e:
        print(f"❌ Conversation test error: {e}")
        return False

def debug_with_pdb():
    """Debug with pdb breakpoint."""
    print("\n🐛 Starting PDB Debug Session...")
    import pdb
    
    # Set a breakpoint
    pdb.set_trace()
    
    # This code will pause execution here
    chatbot = Chatbot()
    response = chatbot.get_response("Debug test message")
    print(f"Debug response: {response}")

def main():
    """Main debug function."""
    print("🚀 Starting Chatbot Debug Session")
    print("=" * 50)
    
    # Test 1: Configuration
    if not test_config():
        return
    
    # Test 2: Chatbot initialization
    chatbot = test_chatbot_initialization()
    if not chatbot:
        return
    
    # Test 3: Simple conversation
    if not test_simple_conversation(chatbot):
        return
    
    print("\n🎉 All tests passed!")
    
    # Ask if user wants to start PDB debug session
    print("\n🐛 Would you like to start an interactive debug session?")
    print("This will pause execution and let you inspect variables.")
    print("Type 'y' to continue with PDB, or any other key to exit.")
    
    user_input = input("Continue with PDB? (y/n): ").strip().lower()
    if user_input == 'y':
        debug_with_pdb()

if __name__ == "__main__":
    main()
