"""
================================================================================
03 - Single Tool (Function Calling)
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ What is a tool in AutoGen?
✓ The register_for_llm pattern
✓ The register_for_execution pattern
✓ How agents use tools
✓ Function calling basics

CONCEPTS COVERED:
----------------
- Tool/function definition
- register_for_llm() decorator
- register_for_execution() decorator
- Two-agent tool calling pattern
- Type hints and annotations

TIME: 20 minutes | DIFFICULTY: ⭐⭐

================================================================================
"""

import os
from typing import Annotated, Literal
from autogen import ConversableAgent


# ============================================================================
# CONCEPT 1: What is a Tool in AutoGen?
# ============================================================================
"""
Tool = A Python function that agents can call to DO SOMETHING.

Examples of tools:
✓ get_weather(city: str) → Get weather data
✓ calculate(a, b, operator) → Do math
✓ search_database(query) → Search for information
✓ send_email(to, subject, body) → Send emails

In AutoGen, tools work with TWO agents:
1. ASSISTANT (has LLM) → SUGGESTS which tool to call
2. USER PROXY (no LLM) → EXECUTES the tool

Pattern:
    ┌─────────────┐                    ┌──────────────┐
    │  Assistant  │  "Use calculator"  │  User Proxy  │
    │  (suggest)  │ ──────────────────→│  (execute)   │
    └─────────────┘                    └──────────────┘
                                             ↓
                                        def calculator()
                                        
This is DIFFERENT from Semantic Kernel:
- Semantic Kernel: Kernel executes functions automatically
- AutoGen: User Proxy executes functions explicitly
"""


# ============================================================================
# CONCEPT 2: Creating Your First Tool
# ============================================================================

def example_1_simple_tool():
    """
    Create a simple tool - a calculator function.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Creating a Simple Tool")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # STEP 1: Define a Python function
    # -----------------------------------------------------------------------
    # This is just a regular Python function!
    
    def calculator(a: int, b: int, operator: str) -> int:
        """
        Perform basic arithmetic operations.
        
        Args:
            a: First number
            b: Second number
            operator: One of +, -, *, /
            
        Returns:
            Result of the operation
        """
        if operator == "+":
            return a + b
        elif operator == "-":
            return a - b
        elif operator == "*":
            return a * b
        elif operator == "/":
            return int(a / b)
        else:
            raise ValueError("Invalid operator")
    
    print("✅ Created a calculator tool!")
    print(f"   Function name: calculator")
    print(f"   Parameters: a, b, operator")
    print(f"   Returns: int")
    
    # Test it directly
    result = calculator(10, 5, "+")
    print(f"\n   Test: calculator(10, 5, '+') = {result}")
    
    # KEY POINT:
    # It's just a normal Python function!
    # The magic is in how we REGISTER it with agents.


# ============================================================================
# CONCEPT 3: The register_for_llm Pattern
# ============================================================================

def example_2_register_for_llm():
    """
    Register a tool so the LLM knows about it.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: register_for_llm()")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Skipping (no API key) - but here's the pattern:")
        print("""
        # 1. Define function
        def calculator(a: int, b: int, operator: str) -> int:
            ...
        
        # 2. Create assistant
        assistant = ConversableAgent(
            name="Assistant",
            llm_config={"config_list": config_list}
        )
        
        # 3. Register for LLM (so it knows about the tool)
        assistant.register_for_llm(
            name="calculator",
            description="A simple calculator"
        )(calculator)
        """)
        return
    
    # -----------------------------------------------------------------------
    # Define the tool
    # -----------------------------------------------------------------------
    def calculator(a: int, b: int, operator: str) -> int:
        """Perform basic arithmetic operations."""
        if operator == "+":
            return a + b
        elif operator == "-":
            return a - b
        elif operator == "*":
            return a * b
        elif operator == "/":
            return int(a / b)
        else:
            raise ValueError("Invalid operator")
    
    # -----------------------------------------------------------------------
    # Create assistant agent
    # -----------------------------------------------------------------------
    config_list = [
        {
            "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ]
    
    assistant = ConversableAgent(
        name="Assistant",
        system_message=(
            "You are a helpful AI assistant. "
            "You can help with simple calculations. "
            "Return 'TERMINATE' when the task is done."
        ),
        llm_config={"config_list": config_list},
    )
    
    # -----------------------------------------------------------------------
    # STEP 3: Register the tool FOR THE LLM
    # -----------------------------------------------------------------------
    # This tells the LLM: "Hey, you can use this tool!"
    
    assistant.register_for_llm(
        name="calculator",
        description="A simple calculator that can add, subtract, multiply, divide"
    )(calculator)
    
    print("✅ Registered calculator tool for LLM!")
    print("   The assistant now KNOWS about the calculator")
    print("   It can SUGGEST using it")
    print("   But it can't EXECUTE it yet (we need User Proxy for that)")


# ============================================================================
# CONCEPT 4: The register_for_execution Pattern
# ============================================================================

def example_3_register_for_execution():
    """
    Register a tool so the User Proxy can execute it.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: register_for_execution()")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # Define the tool
    # -----------------------------------------------------------------------
    def calculator(a: int, b: int, operator: str) -> int:
        """Perform basic arithmetic operations."""
        if operator == "+":
            return a + b
        elif operator == "-":
            return a - b
        elif operator == "*":
            return a * b
        elif operator == "/":
            return int(a / b)
        else:
            raise ValueError("Invalid operator")
    
    # -----------------------------------------------------------------------
    # Create user proxy agent
    # -----------------------------------------------------------------------
    user_proxy = ConversableAgent(
        name="UserProxy",
        llm_config=False,
        human_input_mode="NEVER",
    )
    
    # -----------------------------------------------------------------------
    # Register the tool FOR EXECUTION
    # -----------------------------------------------------------------------
    # This tells the User Proxy: "Hey, you can EXECUTE this tool!"
    
    user_proxy.register_for_execution(
        name="calculator"
    )(calculator)
    
    print("✅ Registered calculator tool for execution!")
    print("   The user proxy can now EXECUTE the calculator")
    print("   When the assistant SUGGESTS using it")


# ============================================================================
# CONCEPT 5: Complete Tool Calling Example
# ============================================================================

def example_4_complete_tool_calling():
    """
    Put it all together: Complete tool calling workflow!
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Complete Tool Calling Workflow")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Skipping (no API key)")
        return
    
    # -----------------------------------------------------------------------
    # STEP 1: Define the tool function
    # -----------------------------------------------------------------------
    # Note: Using Literal for better type hints!
    Operator = Literal["+", "-", "*", "/"]
    
    def calculator(
        a: int,
        b: int,
        operator: Annotated[Operator, "operator"]
    ) -> int:
        """
        Perform basic arithmetic operations.
        
        Args:
            a: First number
            b: Second number
            operator: One of +, -, *, /
            
        Returns:
            Result of the operation
        """
        if operator == "+":
            return a + b
        elif operator == "-":
            return a - b
        elif operator == "*":
            return a * b
        elif operator == "/":
            return int(a / b)
        else:
            raise ValueError("Invalid operator")
    
    # -----------------------------------------------------------------------
    # STEP 2: Create the Assistant (suggests tool calls)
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
            "You are a helpful AI assistant. "
            "You can help with simple calculations using the calculator tool. "
            "Return 'TERMINATE' when the task is done."
        ),
        llm_config={"config_list": config_list},
    )
    
    # -----------------------------------------------------------------------
    # STEP 3: Create the User Proxy (executes tool calls)
    # -----------------------------------------------------------------------
    user_proxy = ConversableAgent(
        name="UserProxy",
        llm_config=False,
        is_termination_msg=lambda msg: msg.get("content") is not None and "TERMINATE" in msg["content"],
        human_input_mode="NEVER",
    )
    
    # -----------------------------------------------------------------------
    # STEP 4: Register the tool with BOTH agents
    # -----------------------------------------------------------------------
    # Assistant: register_for_llm (so it can suggest)
    assistant.register_for_llm(
        name="calculator",
        description="A simple calculator for basic arithmetic"
    )(calculator)
    
    # User Proxy: register_for_execution (so it can execute)
    user_proxy.register_for_execution(
        name="calculator"
    )(calculator)
    
    print("✅ Setup complete!")
    print("   Assistant: Can SUGGEST using calculator")
    print("   User Proxy: Can EXECUTE calculator")
    
    # -----------------------------------------------------------------------
    # STEP 5: Start the conversation!
    # -----------------------------------------------------------------------
    print("\n🔄 Starting conversation...")
    print("-" * 70)
    
    user_proxy.initiate_chat(
        assistant,
        message="What is 123 + 456?",
    )
    
    print("-" * 70)
    print("✅ Conversation complete!")
    
    print("\n📊 WHAT HAPPENED:")
    print("""
    1. UserProxy sends: "What is 123 + 456?"
    2. Assistant (LLM) thinks: "I should use the calculator tool!"
    3. Assistant suggests: calculator(123, 456, "+")
    4. UserProxy EXECUTES: calculator(123, 456, "+") → 579
    5. UserProxy sends result back to Assistant
    6. Assistant responds: "The answer is 579" + TERMINATE
    """)


# ============================================================================
# CONCEPT 6: Type Hints and Annotations
# ============================================================================

def example_5_type_hints():
    """
    Understand the importance of type hints for tools.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Type Hints and Annotations")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # BAD: No type hints
    # -----------------------------------------------------------------------
    def bad_calculator(a, b, operator):
        """This works but LLM won't know parameter types!"""
        if operator == "+":
            return a + b
        return 0
    
    # -----------------------------------------------------------------------
    # GOOD: Basic type hints
    # -----------------------------------------------------------------------
    def good_calculator(a: int, b: int, operator: str) -> int:
        """LLM now knows: a and b are ints, operator is str!"""
        if operator == "+":
            return a + b
        return 0
    
    # -----------------------------------------------------------------------
    # BETTER: Type hints with Literal
    # -----------------------------------------------------------------------
    Operator = Literal["+", "-", "*", "/"]
    
    def better_calculator(a: int, b: int, operator: Operator) -> int:
        """LLM now knows: operator must be one of +, -, *, /"""
        if operator == "+":
            return a + b
        return 0
    
    # -----------------------------------------------------------------------
    # BEST: Annotated with descriptions
    # -----------------------------------------------------------------------
    def best_calculator(
        a: Annotated[int, "The first number"],
        b: Annotated[int, "The second number"],
        operator: Annotated[Operator, "The operation to perform: +, -, *, /"]
    ) -> int:
        """LLM now has DESCRIPTIONS for each parameter!"""
        if operator == "+":
            return a + b
        return 0
    
    print("✅ Type hint examples created!")
    print("\n📋 BEST PRACTICES:")
    print("""
    ❌ BAD:     def func(a, b)
    ✓  GOOD:    def func(a: int, b: int)
    ✓✓ BETTER:  def func(a: int, b: Literal["opt1", "opt2"])
    ✓✓✓ BEST:   def func(a: Annotated[int, "description"])
    
    WHY?
    - Type hints help the LLM understand your function
    - Literal limits valid values
    - Annotated provides descriptions
    - Better type hints = Better tool calling!
    """)


# ============================================================================
# CONCEPT 7: Tool with Multiple Parameters
# ============================================================================

def example_6_complex_tool():
    """
    Create a more complex tool with multiple parameters.
    """
    print("\n" + "="*70)
    print("EXAMPLE 6: Complex Tool Example")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Skipping (no API key)")
        return
    
    # -----------------------------------------------------------------------
    # Define a weather tool (simulated)
    # -----------------------------------------------------------------------
    def get_weather(
        city: Annotated[str, "The city name"],
        country: Annotated[str, "The country code (e.g., US, UK)"] = "US",
        units: Annotated[Literal["celsius", "fahrenheit"], "Temperature units"] = "celsius"
    ) -> str:
        """
        Get weather information for a city (simulated).
        
        Args:
            city: Name of the city
            country: Country code (default: US)
            units: Temperature units (default: celsius)
            
        Returns:
            Weather information string
        """
        # This is simulated - in real use, you'd call a weather API
        return f"Weather in {city}, {country}: 22°{units[0].upper()} and sunny"
    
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
        name="WeatherAssistant",
        system_message=(
            "You are a weather assistant. "
            "Help users get weather information. "
            "Return 'TERMINATE' when done."
        ),
        llm_config={"config_list": config_list},
    )
    
    user_proxy = ConversableAgent(
        name="User",
        llm_config=False,
        is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", ""),
        human_input_mode="NEVER",
        max_consecutive_auto_reply=3,
    )
    
    # -----------------------------------------------------------------------
    # Register the tool
    # -----------------------------------------------------------------------
    assistant.register_for_llm(
        name="get_weather",
        description="Get current weather for a city"
    )(get_weather)
    
    user_proxy.register_for_execution(
        name="get_weather"
    )(get_weather)
    
    print("✅ Created weather tool with optional parameters!")
    
    # -----------------------------------------------------------------------
    # Test it
    # -----------------------------------------------------------------------
    print("\n🔄 Starting conversation...")
    print("-" * 70)
    
    user_proxy.initiate_chat(
        assistant,
        message="What's the weather in London, UK?",
    )
    
    print("-" * 70)
    print("✅ Conversation complete!")


# ============================================================================
# CONCEPT 8: Comparing with Semantic Kernel
# ============================================================================

def example_7_comparison():
    """
    Compare AutoGen and Semantic Kernel tool patterns.
    """
    print("\n" + "="*70)
    print("EXAMPLE 7: AutoGen vs Semantic Kernel Tools")
    print("="*70)
    
    print("\n📊 TOOL PATTERN COMPARISON:")
    print("\n" + "-"*70)
    print("SEMANTIC KERNEL:")
    print("-"*70)
    print("""
    # 1. Define function with decorator
    class MathPlugin:
        @kernel_function
        def calculator(self, a: int, b: int) -> int:
            return a + b
    
    # 2. Add to kernel
    kernel.add_plugin(MathPlugin(), "Math")
    
    # 3. Create agent
    agent = ChatCompletionAgent(kernel=kernel, ...)
    
    # 4. Agent automatically calls functions
    response = await agent.invoke("What is 5+3?")
    """)
    
    print("\n" + "-"*70)
    print("AUTOGEN:")
    print("-"*70)
    print("""
    # 1. Define function (plain Python)
    def calculator(a: int, b: int) -> int:
        return a + b
    
    # 2. Register for LLM (suggestion)
    assistant.register_for_llm(
        name="calculator",
        description="..."
    )(calculator)
    
    # 3. Register for execution
    user_proxy.register_for_execution(
        name="calculator"
    )(calculator)
    
    # 4. Two agents work together
    user_proxy.initiate_chat(assistant, message="What is 5+3?")
    """)
    
    print("\n" + "-"*70)
    print("KEY DIFFERENCES:")
    print("-"*70)
    print("""
    Semantic Kernel:
    ✓ Plugin classes with @kernel_function
    ✓ Kernel manages execution
    ✓ One agent, automatic execution
    
    AutoGen:
    ✓ Plain Python functions
    ✓ TWO registrations (llm + execution)
    ✓ TWO agents (suggester + executor)
    ✓ More explicit control flow
    """)


# ============================================================================
# MAIN FUNCTION
# ============================================================================

def main():
    """
    Run all examples.
    """
    print("\n" + "="*70)
    print("03 - SINGLE TOOL (FUNCTION CALLING)")
    print("Learning how agents use tools")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("\n⚠️  Note: Some examples need OPENAI_API_KEY")
        print("Set it using: set OPENAI_API_KEY=your-key\n")
    
    # Run examples
    example_1_simple_tool()
    example_2_register_for_llm()
    example_3_register_for_execution()
    example_4_complete_tool_calling()
    example_5_type_hints()
    example_6_complex_tool()
    example_7_comparison()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ Tools = Python functions agents can call
    ✅ register_for_llm() = Agent can SUGGEST tool
    ✅ register_for_execution() = Agent can EXECUTE tool
    ✅ Need BOTH registrations for full tool calling
    ✅ Type hints help LLM understand parameters
    ✅ Annotated adds parameter descriptions
    ✅ AutoGen uses two-agent pattern for tools
    
    📝 NEXT STEPS:
    ✓ Run: python 03_single_tool.py
    ✓ Experiment: Create your own tools
    ✓ Next lesson: 04_multiple_tools.py
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    main()

