#!/usr/bin/env python3
"""
Setup script for the ChatGPT chatbot.
This script helps users install dependencies and set up their environment.
"""

import os
import sys
import subprocess
import platform

def print_banner():
    """Print setup banner."""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                    🤖 ChatGPT Chatbot Setup                  ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def check_python_version():
    """Check if Python version is compatible."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required.")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
    return True

def install_dependencies():
    """Install required dependencies."""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def create_env_file():
    """Create .env file if it doesn't exist."""
    env_file = ".env"
    if os.path.exists(env_file):
        print("✅ .env file already exists")
        return True
    
    print("\n🔧 Creating .env file...")
    try:
        with open(env_file, "w") as f:
            f.write("# OpenAI API Configuration\n")
            f.write("OPENAI_API_KEY=your_openai_api_key_here\n\n")
            f.write("# Optional: Model configuration\n")
            f.write("OPENAI_MODEL=gpt-3.5-turbo\n")
            f.write("MAX_TOKENS=1000\n")
            f.write("TEMPERATURE=0.7\n")
        
        print("✅ .env file created successfully!")
        print("⚠️  Please edit the .env file and add your OpenAI API key")
        return True
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return False

def get_openai_api_key():
    """Prompt user for OpenAI API key."""
    print("\n🔑 OpenAI API Key Setup")
    print("You need an OpenAI API key to use this chatbot.")
    print("Get your API key from: https://platform.openai.com/api-keys")
    
    while True:
        api_key = input("\nEnter your OpenAI API key (or press Enter to skip): ").strip()
        if not api_key:
            print("⚠️  You can add your API key later by editing the .env file")
            break
        
        if api_key.startswith("sk-") and len(api_key) > 20:
            # Update .env file with the API key
            try:
                with open(".env", "r") as f:
                    content = f.read()
                
                content = content.replace("OPENAI_API_KEY=your_openai_api_key_here", f"OPENAI_API_KEY={api_key}")
                
                with open(".env", "w") as f:
                    f.write(content)
                
                print("✅ API key saved to .env file!")
                break
            except Exception as e:
                print(f"❌ Failed to save API key: {e}")
                break
        else:
            print("❌ Invalid API key format. API keys should start with 'sk-' and be longer than 20 characters.")

def show_next_steps():
    """Show next steps to the user."""
    print("\n🎉 Setup completed!")
    print("\nNext steps:")
    print("1. If you haven't added your API key yet, edit the .env file")
    print("2. Run the web interface: streamlit run app.py")
    print("3. Or run the CLI version: python cli_chatbot.py")
    print("\nFor more information, see the README.md file")

def main():
    """Main setup function."""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Create .env file
    if not create_env_file():
        sys.exit(1)
    
    # Get API key
    get_openai_api_key()
    
    # Show next steps
    show_next_steps()

if __name__ == "__main__":
    main() 