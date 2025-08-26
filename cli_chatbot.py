#!/usr/bin/env python3
"""
Command-line interface for the ChatGPT chatbot.
Run this script for a terminal-based chat experience.
"""

import sys
import os
from chatbot import Chatbot
from config import Config

def print_banner():
    """Print the application banner."""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                    🍕 Pizza Ordering Bot                     ║
    ║                    Command Line Interface                    ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def print_help():
    """Print help information."""
    help_text = """
    🍕 Pizza Ordering Commands:
    - Type your message to order pizza
    - "menu" or "show menu" - View our pizza menu
    - "order" or "place order" - Start a new order
    - "my order" or "order status" - Check current order
    - "search [pizza type]" - Search for specific pizzas
    - "pricing" or "how much" - View pricing information
    
    General Commands:
    - /help     - Show this help message
    - /clear    - Clear conversation history
    - /stats    - Show conversation statistics
    - /quit     - Exit the application
    - /exit     - Exit the application
    
    Press Ctrl+C to exit at any time.
    """
    print(help_text)

def print_stats(chatbot):
    """Print conversation statistics."""
    summary = chatbot.get_conversation_summary()
    print(f"\n📊 Conversation Statistics:")
    print(f"   Total Messages: {summary['total_messages']}")
    print(f"   User Messages: {summary['user_messages']}")
    print(f"   Assistant Messages: {summary['assistant_messages']}")
    print()

def main():
    """Main function for the CLI chatbot."""
    try:
        # Validate configuration
        Config.validate_config()
        
        # Initialize chatbot
        chatbot = Chatbot()
        
        # Print banner
        print_banner()
        print(f"Model: {Config.OPENAI_MODEL}")
        print(f"Temperature: {Config.TEMPERATURE}")
        print(f"Max Tokens: {Config.MAX_TOKENS}")
        print("\nType /help for available commands.")
        print("=" * 60)
        
        while True:
            try:
                # Get user input
                user_input = input("\n🍕 You: ").strip()
                
                # Handle commands
                if user_input.lower() in ['/quit', '/exit']:
                    print("\n👋 Goodbye! Thanks for chatting!")
                    break
                elif user_input.lower() == '/help':
                    print_help()
                    continue
                elif user_input.lower() == '/clear':
                    chatbot.clear_history()
                    print("\n🗑️ Conversation history cleared!")
                    continue
                elif user_input.lower() == '/stats':
                    print_stats(chatbot)
                    continue
                elif user_input.startswith('/'):
                    print(f"\n❌ Unknown command: {user_input}")
                    print("Type /help for available commands.")
                    continue
                elif not user_input:
                    continue
                
                # Get response from chatbot
                print("\n🍕 Assistant: ", end="", flush=True)
                response = chatbot.get_response(user_input)
                print(response)
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye! Thanks for chatting!")
                break
            except EOFError:
                print("\n\n👋 Goodbye! Thanks for chatting!")
                break
                
    except ValueError as e:
        print(f"\n❌ Configuration Error: {str(e)}")
        print("\nTo fix this, please:")
        print("1. Create a .env file in the project root")
        print("2. Add your OpenAI API key: OPENAI_API_KEY=your_key_here")
        print("3. Restart the application")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main() 