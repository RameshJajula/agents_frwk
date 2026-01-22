"""
================================================================================
03 - Function Tools
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ What are function tools in Agent Framework?
✓ How to define tools (Python functions)
✓ Type annotations with Annotated and Field
✓ Adding tools to agents
✓ How agents use tools

CONCEPTS COVERED:
----------------
- Function tools concept
- Type hints with Annotated
- Pydantic Field for descriptions
- tools parameter
- Automatic tool calling

TIME: 20 minutes | DIFFICULTY: ⭐⭐

================================================================================
"""

import asyncio
import os
from typing import Annotated
from pydantic import Field
from azure.identity.aio import AzureCliCredential


# ============================================================================
# CONCEPT 1: What are Function Tools?
# ============================================================================
"""
Function Tools = Python functions your agent can call!

Example: Weather bot
  Without tools: "I don't have real-time weather data"
  With tools: Calls get_weather(city) → Returns real data!

Agent Framework pattern:
  1. Define Python function
  2. Add type hints (Annotated + Field)
  3. Pass function to agent via tools= parameter
  4. Agent automatically calls it when needed!

SIMPLEST tool pattern of all three frameworks! ✨
"""


# ============================================================================
# EXAMPLE 1: Creating Your First Tool
# ============================================================================

async def example_1_simple_tool():
    """
    Create a simple calculator tool.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Creating Your First Tool")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # STEP 1: Define a Python function
    # -----------------------------------------------------------------------
    # Use Annotated and Field for better descriptions!
    
    def calculator(
        a: Annotated[int, Field(description="First number")],
        b: Annotated[int, Field(description="Second number")],
        operation: Annotated[str, Field(description="Operation: add, subtract, multiply, divide")]
    ) -> str:
        """Perform basic arithmetic operations."""
        if operation == "add":
            return f"{a} + {b} = {a + b}"
        elif operation == "subtract":
            return f"{a} - {b} = {a - b}"
        elif operation == "multiply":
            return f"{a} × {b} = {a * b}"
        elif operation == "divide":
            if b == 0:
                return "Error: Cannot divide by zero"
            return f"{a} ÷ {b} = {a / b}"
        else:
            return f"Unknown operation: {operation}"
    
    print("✅ Created calculator tool!")
    print("   Function: calculator(a, b, operation)")
    print("   Parameters: a (int), b (int), operation (str)")
    print("   Returns: Calculation result")
    
    # Test it directly
    result = calculator(10, 5, "multiply")
    print(f"\n   Test: calculator(10, 5, 'multiply') = {result}")
    
    print("\n💡 KEY POINT:")
    print("   It's just a regular Python function!")
    print("   Annotated + Field help the AI understand it")


# ============================================================================
# EXAMPLE 2: Adding Tool to Agent
# ============================================================================

async def example_2_agent_with_tool():
    """
    Create an agent and give it a tool.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Agent with Tool")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("⚠️  Skipping (environment variables not set)")
        return
    
    from agent_framework.azure import AzureOpenAIChatClient
    
    # -----------------------------------------------------------------------
    # Define the tool
    # -----------------------------------------------------------------------
    def get_weather(
        city: Annotated[str, Field(description="The city name")]
    ) -> str:
        """Get weather for a city (simulated)."""
        # Simulated - in real use, call weather API
        return f"Weather in {city}: 22°C and sunny ☀️"
    
    # -----------------------------------------------------------------------
    # Create agent WITH the tool
    # -----------------------------------------------------------------------
    async with AzureCliCredential() as credential:
        agent = AzureOpenAIChatClient(
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            credential=credential,
            ai_model_id=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini")
        ).create_agent(
            instructions="You are a helpful weather assistant.",
            tools=get_weather  # ← Pass the function here!
        )
        
        print("✅ Created agent with get_weather tool!")
        
        # -----------------------------------------------------------------------
        # Test it!
        # -----------------------------------------------------------------------
        print("\n🔄 Testing tool usage...")
        print("-" * 70)
        
        result = await agent.run("What's the weather in London?")
        print(f"Agent: {result.text}")
        
        print("-" * 70)
        print("\n📊 What happened:")
        print("   1. Agent received question about weather")
        print("   2. Agent saw it has get_weather tool")
        print("   3. Agent called get_weather('London')")
        print("   4. Agent got result: '22°C and sunny'")
        print("   5. Agent used result in its answer")
        print("\n   All automatic! 🎉")


# ============================================================================
# EXAMPLE 3: Multiple Tools
# ============================================================================

async def example_3_multiple_tools():
    """
    Give an agent multiple tools to choose from.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Agent with Multiple Tools")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("⚠️  Skipping (environment variables not set)")
        return
    
    from agent_framework.azure import AzureOpenAIChatClient
    
    # -----------------------------------------------------------------------
    # Define multiple tools
    # -----------------------------------------------------------------------
    def get_weather(
        city: Annotated[str, Field(description="City name")]
    ) -> str:
        """Get current weather for a city."""
        return f"Weather in {city}: 22°C and sunny"
    
    def get_time() -> str:
        """Get current time."""
        from datetime import datetime
        return datetime.now().strftime("%H:%M:%S")
    
    def calculate(
        a: Annotated[int, Field(description="First number")],
        b: Annotated[int, Field(description="Second number")]
    ) -> int:
        """Add two numbers."""
        return a + b
    
    # -----------------------------------------------------------------------
    # Create agent with ALL tools
    # -----------------------------------------------------------------------
    async with AzureCliCredential() as credential:
        agent = AzureOpenAIChatClient(
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            credential=credential,
            ai_model_id=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini")
        ).create_agent(
            instructions="You are a helpful assistant with weather, time, and calculator tools.",
            tools=[get_weather, get_time, calculate]  # ← List of tools!
        )
        
        print("✅ Created agent with 3 tools!")
        print("   1. get_weather(city)")
        print("   2. get_time()")
        print("   3. calculate(a, b)")
        
        # -----------------------------------------------------------------------
        # Test with question requiring tool selection
        # -----------------------------------------------------------------------
        print("\n🔄 Testing tool selection...")
        print("-" * 70)
        
        result = await agent.run("What time is it and what's the weather in Paris?")
        print(f"Agent: {result.text}")
        
        print("-" * 70)
        print("\n💡 The agent:")
        print("   • Analyzed the question")
        print("   • Called get_time() for current time")
        print("   • Called get_weather('Paris') for weather")
        print("   • Combined results in natural language")
        print("\n   It chose the right tools automatically! 🎯")


# ============================================================================
# EXAMPLE 4: Comparison with Other Frameworks
# ============================================================================

def example_4_comparison():
    """
    Compare tool patterns across frameworks.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Tool Pattern Comparison")
    print("="*70)
    
    print("\n📊 HOW TO ADD TOOLS:")
    print("\n" + "-"*70)
    print("SEMANTIC KERNEL:")
    print("-"*70)
    print("""
    class MyPlugin:
        @kernel_function(description="...")
        def my_tool(self, param: str) -> str:
            return result
    
    kernel.add_plugin(MyPlugin(), "MyPlugin")
    agent = ChatCompletionAgent(kernel=kernel)
    
    Steps: 4 (define class, decorator, add to kernel, create agent)
    """)
    
    print("\n" + "-"*70)
    print("AUTOGEN:")
    print("-"*70)
    print("""
    def my_tool(param: str) -> str:
        return result
    
    assistant.register_for_llm(name="my_tool")(my_tool)
    user_proxy.register_for_execution(name="my_tool")(my_tool)
    
    Steps: 3 (define function, register for LLM, register for execution)
    """)
    
    print("\n" + "-"*70)
    print("AGENT FRAMEWORK:")
    print("-"*70)
    print("""
    def my_tool(
        param: Annotated[str, Field(description="...")]
    ) -> str:
        return result
    
    agent = chat_client.create_agent(
        instructions="...",
        tools=my_tool  # ← That's it!
    )
    
    Steps: 2 (define function, pass to agent) ← SIMPLEST!
    """)
    
    print("\n💡 Agent Framework = Simplest tool pattern!")


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("03 - FUNCTION TOOLS")
    print("Learning how agents use tools")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("\n⚠️  Note: Most examples need environment variables\n")
    
    await example_1_simple_tool()
    await example_2_agent_with_tool()
    await example_3_multiple_tools()
    example_4_comparison()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ Tools = Python functions agents can call
    ✅ Use Annotated and Field for descriptions
    ✅ Pass functions via tools= parameter
    ✅ Agent automatically calls tools when needed
    ✅ Can give multiple tools to one agent
    ✅ Simplest tool pattern of all frameworks!
    
    📝 NEXT STEPS:
    ✓ Run: python 03_function_tools.py
    ✓ Experiment: Create your own tools
    ✓ Next lesson: 04_multi_turn_conversation.py
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

