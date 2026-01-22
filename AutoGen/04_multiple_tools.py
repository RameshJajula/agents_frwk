"""
================================================================================
04 - Multiple Tools
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ How to register multiple tools
✓ How the LLM chooses between tools
✓ Tool organization patterns
✓ Working with 3+ tools
✓ Tool calling best practices

CONCEPTS COVERED:
----------------
- Multiple tool registration
- Tool selection by LLM
- Tool naming conventions
- Tool descriptions
- Complex workflows

TIME: 25 minutes | DIFFICULTY: ⭐⭐

================================================================================
"""

import os
from typing import Annotated, Literal
from autogen import ConversableAgent


# ============================================================================
# CONCEPT 1: Why Multiple Tools?
# ============================================================================
"""
In real applications, agents need MULTIPLE tools:

Example: Customer Service Bot
✓ get_order_status(order_id)
✓ cancel_order(order_id)
✓ get_refund_policy()
✓ contact_support(issue)

The LLM decides which tool to use based on:
1. Tool descriptions
2. Function names
3. Parameter types
4. User's request

Think of it like giving your agent a "toolbox" instead of just one tool!
"""


# ============================================================================
# CONCEPT 2: Creating Multiple Tools
# ============================================================================

def example_1_multiple_tools():
    """
    Create a simple toolset: math operations.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Multiple Math Tools")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # Define multiple related tools
    # -----------------------------------------------------------------------
    
    def add(
        a: Annotated[int, "First number"],
        b: Annotated[int, "Second number"]
    ) -> int:
        """Add two numbers together."""
        return a + b
    
    def subtract(
        a: Annotated[int, "First number"],
        b: Annotated[int, "Number to subtract"]
    ) -> int:
        """Subtract b from a."""
        return a - b
    
    def multiply(
        a: Annotated[int, "First number"],
        b: Annotated[int, "Second number"]
    ) -> int:
        """Multiply two numbers."""
        return a * b
    
    def divide(
        a: Annotated[int, "Numerator"],
        b: Annotated[int, "Denominator"]
    ) -> float:
        """Divide a by b."""
        if b == 0:
            return "Error: Division by zero"
        return a / b
    
    print("✅ Created 4 math tools!")
    print("   1. add(a, b)")
    print("   2. subtract(a, b)")
    print("   3. multiply(a, b)")
    print("   4. divide(a, b)")
    
    # KEY POINT:
    # Each function is focused and does ONE thing well!
    # This makes it easier for the LLM to choose the right tool.


# ============================================================================
# CONCEPT 3: Registering Multiple Tools
# ============================================================================

def example_2_register_multiple():
    """
    Register multiple tools with both agents.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Registering Multiple Tools")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Skipping (no API key) - but here's the pattern:")
        print("""
        # Define all tools
        def add(a: int, b: int) -> int: ...
        def subtract(a: int, b: int) -> int: ...
        def multiply(a: int, b: int) -> int: ...
        
        # Register each with assistant
        assistant.register_for_llm(name="add", description="...")(add)
        assistant.register_for_llm(name="subtract", description="...")(subtract)
        assistant.register_for_llm(name="multiply", description="...")(multiply)
        
        # Register each with user proxy
        user_proxy.register_for_execution(name="add")(add)
        user_proxy.register_for_execution(name="subtract")(subtract)
        user_proxy.register_for_execution(name="multiply")(multiply)
        """)
        return
    
    # -----------------------------------------------------------------------
    # Define tools
    # -----------------------------------------------------------------------
    def add(a: int, b: int) -> int:
        """Add two numbers."""
        return a + b
    
    def multiply(a: int, b: int) -> int:
        """Multiply two numbers."""
        return a * b
    
    def power(a: int, b: int) -> int:
        """Raise a to the power of b."""
        return a ** b
    
    # -----------------------------------------------------------------------
    # Create agents
    # -----------------------------------------------------------------------
    config_list = [
        {
            "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ]
    
    assistant = ConversableAgent(
        name="MathAssistant",
        system_message=(
            "You are a math assistant with access to add, multiply, and power tools. "
            "Help users with calculations. "
            "Return 'TERMINATE' when done."
        ),
        llm_config={"config_list": config_list},
    )
    
    user_proxy = ConversableAgent(
        name="User",
        llm_config=False,
        is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", ""),
        human_input_mode="NEVER",
    )
    
    # -----------------------------------------------------------------------
    # Register ALL tools with BOTH agents
    # -----------------------------------------------------------------------
    
    # For assistant (LLM knows about them)
    assistant.register_for_llm(name="add", description="Add two numbers")(add)
    assistant.register_for_llm(name="multiply", description="Multiply two numbers")(multiply)
    assistant.register_for_llm(name="power", description="Raise a to power b")(power)
    
    # For user proxy (can execute them)
    user_proxy.register_for_execution(name="add")(add)
    user_proxy.register_for_execution(name="multiply")(multiply)
    user_proxy.register_for_execution(name="power")(power)
    
    print("✅ Registered 3 tools with both agents!")
    print("\n🔄 Testing with a complex calculation...")
    print("-" * 70)
    
    # Test with a calculation that needs multiple tools
    user_proxy.initiate_chat(
        assistant,
        message="Calculate (3 + 5) * 2 and then raise it to power 2",
    )
    
    print("-" * 70)
    print("✅ Calculation complete!")


# ============================================================================
# CONCEPT 4: How LLM Chooses Tools
# ============================================================================

def example_3_tool_selection():
    """
    Understand how the LLM chooses between multiple tools.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: How LLM Chooses Tools")
    print("="*70)
    
    print("\n📊 TOOL SELECTION FACTORS:")
    print("""
    The LLM chooses tools based on:
    
    1️⃣  FUNCTION NAME
        ✓ get_weather → clearly about weather
        ✓ calculate_tax → clearly about tax calculation
        
    2️⃣  DESCRIPTION
        ✓ "Get current weather for a city"
        ✓ "Calculate sales tax for a purchase"
        
    3️⃣  PARAMETER NAMES & TYPES
        ✓ city: str → expects a city name
        ✓ amount: float, tax_rate: float → expects numbers
        
    4️⃣  DOCSTRING
        ✓ Detailed explanation helps LLM understand usage
    
    5️⃣  USER'S REQUEST
        ✓ "What's the weather?" → get_weather
        ✓ "Calculate tax on $100" → calculate_tax
    """)
    
    print("\n💡 BEST PRACTICES:")
    print("""
    ✓ Clear, descriptive function names
    ✓ Detailed descriptions
    ✓ Good docstrings
    ✓ Type hints on all parameters
    ✓ Annotated with descriptions
    """)


# ============================================================================
# CONCEPT 5: Mixed Tool Types
# ============================================================================

def example_4_mixed_tools():
    """
    Create tools for different purposes (not just math!).
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Mixed Tool Types")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Skipping (no API key)")
        return
    
    # -----------------------------------------------------------------------
    # Define different types of tools
    # -----------------------------------------------------------------------
    
    # 1. Data retrieval tool
    def get_user_info(user_id: Annotated[int, "User ID"]) -> str:
        """Get information about a user."""
        # Simulated database lookup
        users = {
            1: "Alice (alice@example.com)",
            2: "Bob (bob@example.com)",
            3: "Charlie (charlie@example.com)",
        }
        return users.get(user_id, "User not found")
    
    # 2. Calculation tool
    def calculate_discount(
        price: Annotated[float, "Original price"],
        discount_percent: Annotated[int, "Discount percentage"]
    ) -> float:
        """Calculate price after discount."""
        return price * (1 - discount_percent / 100)
    
    # 3. Validation tool
    def validate_email(email: Annotated[str, "Email address"]) -> str:
        """Check if email format is valid."""
        if "@" in email and "." in email:
            return "Valid email"
        return "Invalid email"
    
    # 4. String manipulation tool
    def format_message(
        template: Annotated[str, "Message template"],
        name: Annotated[str, "Person's name"]
    ) -> str:
        """Format a message with a name."""
        return template.replace("{name}", name)
    
    # -----------------------------------------------------------------------
    # Create agents
    # -----------------------------------------------------------------------
    config_list = [
        {
            "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ]
    
    assistant = ConversableAgent(
        name="GeneralAssistant",
        system_message=(
            "You are a helpful assistant with various tools. "
            "You can look up users, calculate discounts, validate emails, and format messages. "
            "Return 'TERMINATE' when done."
        ),
        llm_config={"config_list": config_list},
    )
    
    user_proxy = ConversableAgent(
        name="User",
        llm_config=False,
        is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", ""),
        human_input_mode="NEVER",
        max_consecutive_auto_reply=5,
    )
    
    # -----------------------------------------------------------------------
    # Register all tools
    # -----------------------------------------------------------------------
    tools = [
        ("get_user_info", "Get user information by ID", get_user_info),
        ("calculate_discount", "Calculate discounted price", calculate_discount),
        ("validate_email", "Validate email format", validate_email),
        ("format_message", "Format a message template", format_message),
    ]
    
    for name, desc, func in tools:
        assistant.register_for_llm(name=name, description=desc)(func)
        user_proxy.register_for_execution(name=name)(func)
    
    print("✅ Registered 4 different types of tools!")
    
    # -----------------------------------------------------------------------
    # Test with a complex request
    # -----------------------------------------------------------------------
    print("\n🔄 Testing with multiple tool types...")
    print("-" * 70)
    
    user_proxy.initiate_chat(
        assistant,
        message="Get info for user 1 and validate their email address",
    )
    
    print("-" * 70)
    print("✅ Multi-tool workflow complete!")


# ============================================================================
# CONCEPT 6: Tool Organization Patterns
# ============================================================================

def example_5_organization_patterns():
    """
    Best practices for organizing multiple tools.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Tool Organization Patterns")
    print("="*70)
    
    print("\n📦 ORGANIZATION STRATEGIES:")
    print("""
    1️⃣  BY DOMAIN
        ┌─────────────────┐
        │  User Tools     │
        │  - get_user()   │
        │  - update_user()│
        └─────────────────┘
        ┌─────────────────┐
        │  Order Tools    │
        │  - get_order()  │
        │  - cancel_order()│
        └─────────────────┘
    
    2️⃣  BY ACTION TYPE
        ┌─────────────────┐
        │  Read Tools     │
        │  - get_*()      │
        │  - fetch_*()    │
        └─────────────────┘
        ┌─────────────────┐
        │  Write Tools    │
        │  - create_*()   │
        │  - update_*()   │
        └─────────────────┘
    
    3️⃣  BY COMPLEXITY
        ┌─────────────────┐
        │  Simple Tools   │
        │  - add()        │
        │  - subtract()   │
        └─────────────────┘
        ┌─────────────────┐
        │  Complex Tools  │
        │  - analyze_*()  │
        │  - process_*()  │
        └─────────────────┘
    """)
    
    print("\n💡 NAMING CONVENTIONS:")
    print("""
    ✓ Use verb_noun pattern: get_user, create_order
    ✓ Be specific: calculate_sales_tax (not just calculate)
    ✓ Consistent prefixes: get_*, create_*, update_*
    ✓ Avoid abbreviations: get_customer (not get_cust)
    """)


# ============================================================================
# CONCEPT 7: Tool Registration Helper
# ============================================================================

def example_6_registration_helper():
    """
    Create a helper function to register multiple tools easily.
    """
    print("\n" + "="*70)
    print("EXAMPLE 6: Tool Registration Helper")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # Helper function for bulk registration
    # -----------------------------------------------------------------------
    def register_tools(assistant, user_proxy, tools):
        """
        Register multiple tools with both agents.
        
        Args:
            assistant: The assistant agent
            user_proxy: The user proxy agent
            tools: List of (name, description, function) tuples
        """
        for name, description, func in tools:
            # Register with assistant (for LLM)
            assistant.register_for_llm(
                name=name,
                description=description
            )(func)
            
            # Register with user proxy (for execution)
            user_proxy.register_for_execution(name=name)(func)
        
        print(f"✅ Registered {len(tools)} tools successfully!")
    
    # -----------------------------------------------------------------------
    # Example usage
    # -----------------------------------------------------------------------
    def add(a: int, b: int) -> int:
        return a + b
    
    def multiply(a: int, b: int) -> int:
        return a * b
    
    # Define tools in a clean list
    math_tools = [
        ("add", "Add two numbers", add),
        ("multiply", "Multiply two numbers", multiply),
    ]
    
    print("✅ Created registration helper!")
    print("\n   Usage:")
    print("   register_tools(assistant, user_proxy, math_tools)")
    print("\n   Benefits:")
    print("   - Less code repetition")
    print("   - Easier to maintain")
    print("   - Cleaner organization")


# ============================================================================
# CONCEPT 8: Real-World Example
# ============================================================================

def example_7_real_world():
    """
    A realistic example with multiple tools.
    """
    print("\n" + "="*70)
    print("EXAMPLE 7: Real-World E-Commerce Assistant")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Skipping (no API key)")
        return
    
    # -----------------------------------------------------------------------
    # Define e-commerce tools
    # -----------------------------------------------------------------------
    def search_products(
        query: Annotated[str, "Search query"],
        category: Annotated[str, "Product category"] = "all"
    ) -> str:
        """Search for products."""
        return f"Found 5 products matching '{query}' in {category}"
    
    def get_price(product_id: Annotated[int, "Product ID"]) -> float:
        """Get product price."""
        prices = {1: 29.99, 2: 49.99, 3: 19.99}
        return prices.get(product_id, 0.0)
    
    def calculate_shipping(
        weight: Annotated[float, "Weight in kg"],
        distance: Annotated[int, "Distance in km"]
    ) -> float:
        """Calculate shipping cost."""
        return round(weight * 0.5 + distance * 0.1, 2)
    
    def apply_coupon(
        price: Annotated[float, "Original price"],
        coupon_code: Annotated[str, "Coupon code"]
    ) -> float:
        """Apply coupon code to price."""
        coupons = {"SAVE10": 0.1, "SAVE20": 0.2, "HALF": 0.5}
        discount = coupons.get(coupon_code, 0)
        return round(price * (1 - discount), 2)
    
    # -----------------------------------------------------------------------
    # Create agents
    # -----------------------------------------------------------------------
    config_list = [
        {
            "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ]
    
    assistant = ConversableAgent(
        name="ShoppingAssistant",
        system_message=(
            "You are a helpful e-commerce assistant. "
            "You can search products, check prices, calculate shipping, and apply coupons. "
            "Help customers with their shopping needs. "
            "Return 'TERMINATE' when done."
        ),
        llm_config={"config_list": config_list},
    )
    
    user_proxy = ConversableAgent(
        name="Customer",
        llm_config=False,
        is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", ""),
        human_input_mode="NEVER",
        max_consecutive_auto_reply=10,
    )
    
    # -----------------------------------------------------------------------
    # Register tools
    # -----------------------------------------------------------------------
    tools = [
        ("search_products", "Search for products by query and category", search_products),
        ("get_price", "Get price for a product by ID", get_price),
        ("calculate_shipping", "Calculate shipping cost based on weight and distance", calculate_shipping),
        ("apply_coupon", "Apply a coupon code to a price", apply_coupon),
    ]
    
    for name, desc, func in tools:
        assistant.register_for_llm(name=name, description=desc)(func)
        user_proxy.register_for_execution(name=name)(func)
    
    print("✅ Created e-commerce assistant with 4 tools!")
    
    # -----------------------------------------------------------------------
    # Test with complex workflow
    # -----------------------------------------------------------------------
    print("\n🔄 Testing e-commerce workflow...")
    print("-" * 70)
    
    user_proxy.initiate_chat(
        assistant,
        message=(
            "I want to buy product ID 2. "
            "Can you tell me the price, then apply coupon SAVE20?"
        ),
    )
    
    print("-" * 70)
    print("✅ E-commerce workflow complete!")


# ============================================================================
# MAIN FUNCTION
# ============================================================================

def main():
    """
    Run all examples.
    """
    print("\n" + "="*70)
    print("04 - MULTIPLE TOOLS")
    print("Learning to work with multiple tools")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("\n⚠️  Note: Some examples need OPENAI_API_KEY\n")
    
    # Run examples
    example_1_multiple_tools()
    example_2_register_multiple()
    example_3_tool_selection()
    example_4_mixed_tools()
    example_5_organization_patterns()
    example_6_registration_helper()
    example_7_real_world()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ Register multiple tools with both agents
    ✅ LLM chooses tools based on name, description, context
    ✅ Mix different tool types (data, calculation, validation)
    ✅ Organize tools by domain, action, or complexity
    ✅ Use clear naming conventions
    ✅ Create helper functions for bulk registration
    ✅ Build real-world multi-tool workflows
    
    📝 NEXT STEPS:
    ✓ Run: python 04_multiple_tools.py
    ✓ Experiment: Create your own toolset
    ✓ Next lesson: 05_multi_agent_chat.py
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    main()

