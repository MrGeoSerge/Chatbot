#!/usr/bin/env python3
"""
Pizza menu and order management system for the pizza ordering chatbot.
"""

from typing import Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime
import json

@dataclass
class PizzaItem:
    """Represents a pizza item on the menu."""
    name: str
    description: str
    base_price: float
    size_options: List[str]
    available_toppings: List[str]
    category: str

@dataclass
class OrderItem:
    """Represents an item in a customer's order."""
    pizza: PizzaItem
    size: str
    quantity: int
    toppings: List[str]
    special_instructions: str = ""

@dataclass
class Order:
    """Represents a complete customer order."""
    order_id: str
    customer_name: str
    items: List[OrderItem]
    total_amount: float
    delivery_address: str
    phone_number: str
    order_time: datetime
    status: str = "pending"
    estimated_delivery: Optional[datetime] = None

class PizzaMenu:
    """Manages the pizza menu and pricing."""
    
    def __init__(self):
        self.pizzas = self._initialize_menu()
        self.size_prices = {
            "Small (10\")": 1.0,
            "Medium (12\")": 1.3,
            "Large (14\")": 1.6,
            "Extra Large (16\")": 2.0
        }
        self.topping_prices = {
            "Pepperoni": 2.50,
            "Mushrooms": 1.50,
            "Onions": 1.00,
            "Sausage": 2.50,
            "Green Peppers": 1.50,
            "Black Olives": 1.50,
            "Extra Cheese": 2.00,
            "Bacon": 3.00,
            "Ham": 2.50,
            "Pineapple": 1.50,
            "Spinach": 1.50,
            "Tomatoes": 1.00,
            "Jalapeños": 1.50,
            "Anchovies": 2.50
        }
    
    def _initialize_menu(self) -> Dict[str, PizzaItem]:
        """Initialize the pizza menu."""
        return {
            "margherita": PizzaItem(
                name="Margherita",
                description="Classic tomato sauce with mozzarella cheese and fresh basil",
                base_price=12.99,
                size_options=["Small (10\")", "Medium (12\")", "Large (14\")", "Extra Large (16\")"],
                available_toppings=["Extra Cheese", "Pepperoni", "Mushrooms", "Onions", "Green Peppers"],
                category="Classic"
            ),
            "pepperoni": PizzaItem(
                name="Pepperoni",
                description="Spicy pepperoni with melted cheese on tomato sauce",
                base_price=14.99,
                size_options=["Small (10\")", "Medium (12\")", "Large (14\")", "Extra Large (16\")"],
                available_toppings=["Extra Cheese", "Mushrooms", "Onions", "Sausage", "Green Peppers"],
                category="Classic"
            ),
            "supreme": PizzaItem(
                name="Supreme",
                description="Loaded with pepperoni, sausage, mushrooms, onions, green peppers, and black olives",
                base_price=18.99,
                size_options=["Small (10\")", "Medium (12\")", "Large (14\")", "Extra Large (16\")"],
                available_toppings=["Extra Cheese", "Bacon", "Ham", "Pineapple", "Jalapeños"],
                category="Specialty"
            ),
            "hawaiian": PizzaItem(
                name="Hawaiian",
                description="Ham and pineapple with melted cheese on tomato sauce",
                base_price=16.99,
                size_options=["Small (10\")", "Medium (12\")", "Large (14\")", "Extra Large (16\")"],
                available_toppings=["Extra Cheese", "Bacon", "Pepperoni", "Mushrooms", "Green Peppers"],
                category="Specialty"
            ),
            "veggie": PizzaItem(
                name="Veggie Delight",
                description="Fresh mushrooms, onions, green peppers, black olives, and tomatoes",
                base_price=15.99,
                size_options=["Small (10\")", "Medium (12\")", "Large (14\")", "Extra Large (16\")"],
                available_toppings=["Extra Cheese", "Spinach", "Pineapple", "Jalapeños", "Tomatoes"],
                category="Vegetarian"
            ),
            "bbq_chicken": PizzaItem(
                name="BBQ Chicken",
                description="Grilled chicken with BBQ sauce, onions, and mozzarella cheese",
                base_price=17.99,
                size_options=["Small (10\")", "Medium (12\")", "Large (14\")", "Extra Large (16\")"],
                available_toppings=["Extra Cheese", "Bacon", "Mushrooms", "Green Peppers", "Pineapple"],
                category="Specialty"
            ),
            "meat_lovers": PizzaItem(
                name="Meat Lovers",
                description="Pepperoni, sausage, bacon, and ham with melted cheese",
                base_price=19.99,
                size_options=["Small (10\")", "Medium (12\")", "Large (14\")", "Extra Large (16\")"],
                available_toppings=["Extra Cheese", "Mushrooms", "Onions", "Green Peppers", "Black Olives"],
                category="Specialty"
            )
        }
    
    def get_menu_display(self) -> str:
        """Get a formatted menu display string."""
        menu_text = "🍕 **PIZZA MENU** 🍕\n\n"
        
        categories = {}
        for pizza_id, pizza in self.pizzas.items():
            if pizza.category not in categories:
                categories[pizza.category] = []
            categories[pizza.category].append(pizza)
        
        for category, pizzas in categories.items():
            menu_text += f"**{category} Pizzas:**\n"
            for pizza in pizzas:
                menu_text += f"• **{pizza.name}** - ${pizza.base_price:.2f}\n"
                menu_text += f"  _{pizza.description}_\n\n"
        
        menu_text += "**Available Sizes:**\n"
        for size, multiplier in self.size_prices.items():
            menu_text += f"• {size} (x{multiplier:.1f} base price)\n"
        
        menu_text += "\n**Available Toppings:**\n"
        for topping, price in self.topping_prices.items():
            menu_text += f"• {topping} - ${price:.2f}\n"
        
        return menu_text
    
    def calculate_price(self, pizza_id: str, size: str, toppings: List[str]) -> float:
        """Calculate the total price for a pizza with size and toppings."""
        if pizza_id not in self.pizzas:
            return 0.0
        
        pizza = self.pizzas[pizza_id]
        base_price = pizza.base_price
        
        # Apply size multiplier
        if size in self.size_prices:
            base_price *= self.size_prices[size]
        
        # Add topping prices
        topping_cost = sum(self.topping_prices.get(topping, 0) for topping in toppings)
        
        return base_price + topping_cost
    
    def get_pizza_info(self, pizza_id: str) -> Optional[PizzaItem]:
        """Get pizza information by ID."""
        return self.pizzas.get(pizza_id)
    
    def search_pizzas(self, query: str) -> List[PizzaItem]:
        """Search pizzas by name or description."""
        query = query.lower()
        results = []
        
        for pizza in self.pizzas.values():
            if (query in pizza.name.lower() or 
                query in pizza.description.lower() or
                query in pizza.category.lower()):
                results.append(pizza)
        
        return results

class OrderManager:
    """Manages customer orders."""
    
    def __init__(self):
        self.orders: Dict[str, Order] = {}
        self.menu = PizzaMenu()
        self.order_counter = 1
    
    def create_order(self, customer_name: str, delivery_address: str, phone_number: str) -> Order:
        """Create a new order."""
        order_id = f"ORD-{datetime.now().strftime('%Y%m%d')}-{self.order_counter:03d}"
        self.order_counter += 1
        
        order = Order(
            order_id=order_id,
            customer_name=customer_name,
            items=[],
            total_amount=0.0,
            delivery_address=delivery_address,
            phone_number=phone_number,
            order_time=datetime.now()
        )
        
        self.orders[order_id] = order
        return order
    
    def add_item_to_order(self, order_id: str, pizza_id: str, size: str, 
                         quantity: int, toppings: List[str], special_instructions: str = "") -> bool:
        """Add an item to an existing order."""
        if order_id not in self.orders:
            return False
        
        pizza = self.menu.get_pizza_info(pizza_id)
        if not pizza:
            return False
        
        order_item = OrderItem(
            pizza=pizza,
            size=size,
            quantity=quantity,
            toppings=toppings,
            special_instructions=special_instructions
        )
        
        self.orders[order_id].items.append(order_item)
        self._update_order_total(order_id)
        return True
    
    def _update_order_total(self, order_id: str):
        """Update the total amount for an order."""
        order = self.orders[order_id]
        total = 0.0
        
        for item in order.items:
            item_price = self.menu.calculate_price(
                next(k for k, v in self.menu.pizzas.items() if v.name == item.pizza.name),
                item.size,
                item.toppings
            )
            total += item_price * item.quantity
        
        order.total_amount = total
    
    def get_order_summary(self, order_id: str) -> str:
        """Get a formatted order summary."""
        if order_id not in self.orders:
            return "Order not found."
        
        order = self.orders[order_id]
        summary = f"📋 **Order Summary - {order.order_id}**\n\n"
        summary += f"**Customer:** {order.customer_name}\n"
        summary += f"**Phone:** {order.phone_number}\n"
        summary += f"**Delivery Address:** {order.delivery_address}\n"
        summary += f"**Order Time:** {order.order_time.strftime('%Y-%m-%d %H:%M')}\n"
        summary += f"**Status:** {order.status.title()}\n\n"
        
        summary += "**Items:**\n"
        for i, item in enumerate(order.items, 1):
            summary += f"{i}. **{item.pizza.name}** ({item.size})\n"
            summary += f"   Quantity: {item.quantity}\n"
            if item.toppings:
                summary += f"   Toppings: {', '.join(item.toppings)}\n"
            if item.special_instructions:
                summary += f"   Special Instructions: {item.special_instructions}\n"
            summary += "\n"
        
        summary += f"**Total Amount: ${order.total_amount:.2f}**\n"
        
        if order.estimated_delivery:
            summary += f"**Estimated Delivery:** {order.estimated_delivery.strftime('%Y-%m-%d %H:%M')}\n"
        
        return summary
    
    def update_order_status(self, order_id: str, status: str):
        """Update the status of an order."""
        if order_id in self.orders:
            self.orders[order_id].status = status
    
    def get_order(self, order_id: str) -> Optional[Order]:
        """Get an order by ID."""
        return self.orders.get(order_id)
