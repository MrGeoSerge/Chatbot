import openai
from typing import List, Dict, Any
import streamlit as st
from config import Config
import pdb  # For debugging

class Chatbot:
    """Main chatbot class for handling conversations with OpenAI's GPT models."""
    
    def __init__(self):
        """Initialize the chatbot with OpenAI client."""
        self.client = openai.OpenAI(api_key=Config.OPENAI_API_KEY)
        self.conversation_history: List[Dict[str, str]] = []
        
    def add_message(self, role: str, content: str):
        """Add a message to the conversation history."""
        self.conversation_history.append({
            "role": role,
            "content": content
        })
        
    def get_response(self, user_message: str) -> str:
        """Get a response from the chatbot for the given user message."""
        try:
            # Debug: Print user message
            print(f"DEBUG: Received message: {user_message}")
            
            # Add user message to conversation history
            self.add_message("user", user_message)
            
            # Prepare messages for API call
            messages = self.conversation_history.copy()
            
            # Debug: Print API call details
            print(f"DEBUG: Making API call with model: {Config.OPENAI_MODEL}")
            print(f"DEBUG: Messages count: {len(messages)}")
            
            # Make API call to OpenAI
            response = self.client.chat.completions.create(
                model=Config.OPENAI_MODEL,
                messages=messages,
                max_tokens=Config.MAX_TOKENS,
                temperature=Config.TEMPERATURE
            )
            
            # Extract assistant's response
            assistant_response = response.choices[0].message.content
            
            # Add assistant response to conversation history
            self.add_message("assistant", assistant_response)
            
            return assistant_response
            
        except openai.AuthenticationError:
            return "❌ Authentication error: Please check your OpenAI API key."
        except openai.RateLimitError:
            return "❌ Rate limit exceeded: Please wait a moment before trying again."
        except openai.APIError as e:
            return f"❌ API error: {str(e)}"
        except Exception as e:
            return f"❌ An unexpected error occurred: {str(e)}"
    
    def clear_history(self):
        """Clear the conversation history."""
        self.conversation_history = []
        
    def get_conversation_summary(self) -> Dict[str, Any]:
        """Get a summary of the current conversation."""
        return {
            "total_messages": len(self.conversation_history),
            "user_messages": len([msg for msg in self.conversation_history if msg["role"] == "user"]),
            "assistant_messages": len([msg for msg in self.conversation_history if msg["role"] == "assistant"])
        } 