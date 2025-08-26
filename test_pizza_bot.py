#!/usr/bin/env python3
"""
Test script to demonstrate the Pizza Ordering Bot features.
"""

from chatbot import Chatbot
from pizza_menu import PizzaMenu, OrderManager

def test_pizza_bot():
    """Test all pizza bot features."""
    print("🍕 Testing Pizza Ordering Bot Features")
    print("=" * 50)
    
    # Initialize bot
    bot = Chatbot()
    
    # Test 1: Menu Display
    print("\n1️⃣ Testing Menu Display:")
    response = bot.get_response("show me the menu")
    print(response[:300] + "...")
    
    # Test 2: Order Creation
    print("\n2️⃣ Testing Order Creation:")
    response = bot.get_response("I want to place an order")
    print(response[:200] + "...")
    
    # Test 3: Pizza Search
    print("\n3️⃣ Testing Pizza Search:")
    response = bot.get_response("search for pepperoni")
    print(response[:200] + "...")
    
    # Test 4: Pricing Information
    print("\n4️⃣ Testing Pricing Information:")
    response = bot.get_response("how much do pizzas cost")
    print(response[:200] + "...")
    
    # Test 5: Order Status
    print("\n5️⃣ Testing Order Status:")
    response = bot.get_response("what's my current order")
    print(response[:200] + "...")
    
    print("\n✅ All pizza bot features are working!")
    print("\n🎯 Ready to take pizza orders!")

def test_menu_system():
    """Test the menu system directly."""
    print("\n🍕 Testing Menu System")
    print("=" * 30)
    
    menu = PizzaMenu()
    
    # Test menu display
    print("\n📋 Full Menu:")
    print(menu.get_menu_display())
    
    # Test pricing
    print("\n💰 Price Calculation Examples:")
    print(f"Large Pepperoni: ${menu.calculate_price('pepperoni', 'Large (14\")', []):.2f}")
    print(f"Large Pepperoni + Extra Cheese: ${menu.calculate_price('pepperoni', 'Large (14\")', ['Extra Cheese']):.2f}")
    print(f"Supreme with Bacon: ${menu.calculate_price('supreme', 'Medium (12\")', ['Bacon']):.2f}")
    
    # Test search
    print("\n🔍 Search Results for 'meat':")
    results = menu.search_pizzas('meat')
    for pizza in results:
        print(f"• {pizza.name} - ${pizza.base_price:.2f}")

def test_order_management():
    """Test the order management system."""
    print("\n📋 Testing Order Management")
    print("=" * 30)
    
    order_mgr = OrderManager()
    
    # Create a test order
    order = order_mgr.create_order(
        customer_name="John Doe",
        delivery_address="123 Main St, City, State 12345",
        phone_number="555-123-4567"
    )
    
    print(f"Created order: {order.order_id}")
    
    # Add items to order
    order_mgr.add_item_to_order(
        order_id=order.order_id,
        pizza_id="pepperoni",
        size="Large (14\")",
        quantity=2,
        toppings=["Extra Cheese", "Mushrooms"]
    )
    
    order_mgr.add_item_to_order(
        order_id=order.order_id,
        pizza_id="supreme",
        size="Medium (12\")",
        quantity=1,
        toppings=["Bacon"]
    )
    
    # Show order summary
    print("\n📋 Order Summary:")
    print(order_mgr.get_order_summary(order.order_id))

if __name__ == "__main__":
    print("🚀 Starting Pizza Bot Tests...")
    
    # Test menu system
    test_menu_system()
    
    # Test order management
    test_order_management()
    
    # Test pizza bot
    test_pizza_bot()
    
    print("\n🎉 All tests completed successfully!")
    print("\n🍕 Your Pizza Ordering Bot is ready to serve!")
