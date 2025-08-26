import openai
from typing import List, Dict, Any
import streamlit as st
from config import Config
import pdb  # For debugging
from pizza_menu import PizzaMenu, OrderManager

class Chatbot:
    """Main chatbot class for handling conversations with OpenAI's GPT models."""
    
    def __init__(self):
        """Initialize the chatbot with OpenAI client."""
        self.client = openai.OpenAI(api_key=Config.OPENAI_API_KEY)
        self.conversation_history: List[Dict[str, str]] = []
        self.menu = PizzaMenu()
        self.order_manager = OrderManager()
        self.current_order_id = None
        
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
            
            # Check for pizza-specific commands
            pizza_response = self._handle_pizza_commands(user_message)
            if pizza_response:
                return pizza_response
            
            # Add user message to conversation history
            self.add_message("user", user_message)
            
            # Prepare messages for API call with pizza context
            messages = self._prepare_pizza_context()
            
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
    
    def _handle_pizza_commands(self, user_message: str) -> str:
        """Handle pizza-specific commands and queries."""
        message_lower = user_message.lower()
        
        # Show menu
        if any(word in message_lower for word in ["menu", "show menu", "what do you have", "pizzas"]):
            return self.menu.get_menu_display()
        
        # Start new order
        if any(word in message_lower for word in ["order", "place order", "new order", "start order"]):
            return self._start_new_order()
        
        # Show current order
        if any(word in message_lower for word in ["my order", "current order", "order status", "what did i order"]):
            if self.current_order_id:
                return self.order_manager.get_order_summary(self.current_order_id)
            else:
                return "You don't have an active order. Say 'order' or 'place order' to start a new order!"
        
        # Search pizzas
        if any(word in message_lower for word in ["search", "find", "looking for"]):
            return self._search_pizzas(user_message)
        
        # Pricing information
        if any(word in message_lower for word in ["price", "cost", "how much", "pricing"]):
            return self._get_pricing_info()
        
        return None
    
    def _prepare_pizza_context(self) -> List[Dict[str, str]]:
        """Prepare messages with pizza ordering context."""
        system_prompt = """You are a friendly and helpful pizza ordering assistant for a pizza restaurant. 

Your role is to:
1. Help customers browse the menu and find pizzas they like
2. Assist with placing orders and customizing pizzas
3. Answer questions about pricing, delivery, and special offers
4. Provide excellent customer service with a warm, welcoming tone

Key information:
- You have access to a full pizza menu with various categories (Classic, Specialty, Vegetarian)
- Pizzas come in 4 sizes: Small (10"), Medium (12"), Large (14"), Extra Large (16")
- Customers can add toppings for additional cost
- You can help calculate prices and create order summaries
- Always be polite, helpful, and enthusiastic about pizza!

Current capabilities:
- Show menu: Ask for "menu" or "show menu"
- Start order: Say "order" or "place order"
- Check order: Ask "my order" or "order status"
- Search pizzas: Ask "search for [pizza type]"
- Pricing: Ask about "prices" or "how much"

Remember to be conversational and make ordering pizza fun and easy!"""

        messages = [{"role": "system", "content": system_prompt}]
        messages.extend(self.conversation_history)
        return messages
    
    def _start_new_order(self) -> str:
        """Start a new pizza order."""
        if self.current_order_id:
            return f"You already have an active order ({self.current_order_id}). Would you like to see your current order or start fresh?"
        
        # For now, create a placeholder order
        # In a real implementation, you'd collect customer details
        self.current_order_id = "ORD-20250125-001"  # Placeholder
        
        return """🍕 **New Order Started!** 🍕

Great! I'm ready to help you order some delicious pizza. 

**What would you like to do?**
• Say "menu" to see our pizza selection
• Tell me what pizza you'd like to order
• Ask about our specials or recommendations

**To complete your order, I'll need:**
• Your name
• Delivery address
• Phone number
• Pizza preferences (type, size, toppings)

What would you like to start with?"""
    
    def _search_pizzas(self, query: str) -> str:
        """Search for pizzas based on user query."""
        results = self.menu.search_pizzas(query)
        
        if not results:
            return f"I couldn't find any pizzas matching '{query}'. Try saying 'menu' to see our full selection!"
        
        response = f"🍕 **Search Results for '{query}':**\n\n"
        for pizza in results:
            response += f"• **{pizza.name}** - ${pizza.base_price:.2f}\n"
            response += f"  _{pizza.description}_\n"
            response += f"  Category: {pizza.category}\n\n"
        
        response += "Would you like to order any of these pizzas?"
        return response
    
    def _get_pricing_info(self) -> str:
        """Get pricing information."""
        return """💰 **Pricing Information** 💰

**Base Pizza Prices:**
• Margherita: $12.99
• Pepperoni: $14.99
• Supreme: $18.99
• Hawaiian: $16.99
• Veggie Delight: $15.99
• BBQ Chicken: $17.99
• Meat Lovers: $19.99

**Size Multipliers:**
• Small (10"): x1.0 (base price)
• Medium (12"): x1.3
• Large (14"): x1.6
• Extra Large (16"): x2.0

**Topping Prices:**
• Pepperoni, Sausage: $2.50
• Bacon: $3.00
• Ham: $2.50
• Extra Cheese: $2.00
• Mushrooms, Green Peppers, Black Olives, Pineapple, Spinach, Jalapeños: $1.50
• Onions, Tomatoes: $1.00
• Anchovies: $2.50

**Example:** A Large Pepperoni with Extra Cheese would be:
$14.99 × 1.6 + $2.00 = $25.98

Would you like to see the full menu or start an order?""" 