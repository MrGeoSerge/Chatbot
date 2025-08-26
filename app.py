import streamlit as st
import time
from chatbot import Chatbot
from config import Config

def initialize_session_state():
    """Initialize session state variables."""
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = Chatbot()
    if 'messages' not in st.session_state:
        st.session_state.messages = []

def main():
    """Main application function."""
    # Configure page
    st.set_page_config(
        page_title=Config.APP_TITLE,
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session state
    initialize_session_state()
    
    # Header
    st.title("🍕 " + Config.APP_TITLE)
    st.markdown(Config.APP_DESCRIPTION)
    
    # Pizza-specific welcome message
    st.markdown("""
    👋 **Welcome to our Pizza Ordering Bot!** 
    
    I'm here to help you order delicious pizza. You can:
    • Ask for the **menu** to see our pizza selection
    • **Start an order** by saying "order" or "place order"
    • **Search** for specific pizzas
    • Ask about **pricing** and **delivery**
    • Get **recommendations** based on your preferences
    
    Just type your message below and let's get started! 🍕
    """)
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # Model selection
        model = st.selectbox(
            "Choose Model",
            ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo-preview"],
            index=0
        )
        
        # Temperature slider
        temperature = st.slider(
            "Temperature (Creativity)",
            min_value=0.0,
            max_value=2.0,
            value=0.7,
            step=0.1,
            help="Higher values make output more creative, lower values make it more focused"
        )
        
        # Max tokens
        max_tokens = st.slider(
            "Max Tokens",
            min_value=100,
            max_value=4000,
            value=1000,
            step=100,
            help="Maximum number of tokens in the response"
        )
        
        # Update config
        Config.OPENAI_MODEL = model
        Config.TEMPERATURE = temperature
        Config.MAX_TOKENS = max_tokens
        
        st.divider()
        
        # Conversation stats
        summary = st.session_state.chatbot.get_conversation_summary()
        st.metric("Total Messages", summary["total_messages"])
        st.metric("User Messages", summary["user_messages"])
        st.metric("Assistant Messages", summary["assistant_messages"])
        
        st.divider()
        
        # Clear conversation button
        if st.button("🗑️ Clear Conversation", type="secondary"):
            st.session_state.chatbot.clear_history()
            st.session_state.messages = []
            st.rerun()
    
    # Main chat area
    chat_container = st.container()
    
    with chat_container:
        # Display chat messages
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
        
        # Chat input
        if prompt := st.chat_input("🍕 What would you like to order today?"):
            # Add user message to chat
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # Get and display assistant response
            with st.chat_message("assistant"):
                message_placeholder = st.empty()
                full_response = ""
                
                # Simulate typing effect
                with st.spinner("🤔 Thinking..."):
                    response = st.session_state.chatbot.get_response(prompt)
                
                # Display response with typing effect
                for chunk in response.split():
                    full_response += chunk + " "
                    time.sleep(0.05)
                    message_placeholder.markdown(full_response + "▌")
                
                message_placeholder.markdown(full_response)
            
            # Add assistant response to chat
            st.session_state.messages.append({"role": "assistant", "content": response})
    
    # Footer
    st.divider()
    st.markdown(
        """
        <div style='text-align: center; color: #666; font-size: 0.8em;'>
            Built with ❤️ using Python, OpenAI, and Streamlit
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    try:
        # Validate configuration
        Config.validate_config()
        main()
    except ValueError as e:
        st.error(f"Configuration Error: {str(e)}")
        st.info(
            "To fix this, please:\n"
            "1. Create a `.env` file in the project root\n"
            "2. Add your OpenAI API key: `OPENAI_API_KEY=your_key_here`\n"
            "3. Restart the application"
        )
    except Exception as e:
        st.error(f"An unexpected error occurred: {str(e)}") 