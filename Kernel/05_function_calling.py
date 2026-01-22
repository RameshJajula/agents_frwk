"""
Level 2: Intermediate - Advanced Function Calling
=================================================

Master different function calling strategies and control
how your agent uses functions.

What you'll learn:
- FunctionChoiceBehavior options
- Filtering which functions to use
- Required vs Auto function calling
- Controlling function execution
"""

import asyncio
import os
from typing import Annotated

from semantic_kernel import Kernel
from semantic_kernel.agents import ChatCompletionAgent
from semantic_kernel.connectors.ai import FunctionChoiceBehavior
from semantic_kernel.connectors.ai.open_ai import (
    AzureChatCompletion,
    AzureChatPromptExecutionSettings
)
from semantic_kernel.functions import kernel_function, KernelArguments


# Sample plugin for demonstrations
class WeatherPlugin:
    @kernel_function(description="Get current weather")
    def get_weather(self, location: Annotated[str, "City name"]) -> str:
        return f"Weather in {location}: Sunny, 72°F"
    
    @kernel_function(description="Get 5-day forecast")
    def get_forecast(self, location: Annotated[str, "City name"]) -> str:
        return f"Forecast for {location}: Sun, Rain, Sun, Cloud, Sun"


async def main():
    """Learn about function calling strategies."""
    
    print("\n" + "="*60)
    print("LESSON 5: Advanced Function Calling")
    print("="*60)
    
    # Setup kernel
    kernel = Kernel()
    kernel.add_service(AzureChatCompletion(
        deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
        endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    ))
    kernel.add_plugin(WeatherPlugin(), "Weather")
    
    
    # ====================================================================
    # STRATEGY 1: Auto (Default)
    # ====================================================================
    print("\n🤖 STRATEGY 1: FunctionChoiceBehavior.Auto()")
    print("-" * 60)
    
    print("""
Auto Function Calling:
  - Agent decides IF and WHEN to call functions
  - Can call multiple functions
  - Can call functions in sequence
  - Most common and flexible approach
  
Use when:
  ✓ You want the agent to be smart about function usage
  ✓ Functions are optional tools
  ✓ Agent might not need functions for every query
    """)
    
    settings_auto = AzureChatPromptExecutionSettings()
    settings_auto.function_choice_behavior = FunctionChoiceBehavior.Auto()
    
    agent_auto = ChatCompletionAgent(
        kernel=kernel,
        name="AutoAgent",
        instructions="Use weather functions when appropriate.",
        arguments=KernelArguments(settings=settings_auto)
    )
    
    print("✓ Agent with Auto function calling created")
    
    
    # ====================================================================
    # STRATEGY 2: Auto with Filters
    # ====================================================================
    print("\n🎯 STRATEGY 2: Auto with Function Filters")
    print("-" * 60)
    
    print("""
Filtered Auto Calling:
  - Same as Auto, but only specific functions available
  - Useful when you have many functions but want to limit them
  - Improves accuracy by reducing choices
  
Use when:
  ✓ You have many functions but only some are relevant
  ✓ You want to prevent certain functions from being called
  ✓ Different contexts need different functions
    """)
    
    settings_filtered = AzureChatPromptExecutionSettings()
    settings_filtered.function_choice_behavior = FunctionChoiceBehavior.Auto(
        filters={"included_functions": ["get_weather"]}  # Only allow get_weather
    )
    
    agent_filtered = ChatCompletionAgent(
        kernel=kernel,
        name="FilteredAgent",
        instructions="Use available weather functions.",
        arguments=KernelArguments(settings=settings_filtered)
    )
    
    print("✓ Agent with filtered functions created")
    print("  Allowed functions: get_weather only")
    print("  Blocked functions: get_forecast")
    
    
    # ====================================================================
    # STRATEGY 3: Required
    # ====================================================================
    print("\n⚡ STRATEGY 3: FunctionChoiceBehavior.Required()")
    print("-" * 60)
    
    print("""
Required Function Calling:
  - Agent MUST call a function
  - Cannot respond without calling a function
  - Useful for structured output
  - Forces agent to use tools
  
Use when:
  ✓ You always want a function to be called
  ✓ Building structured workflows
  ✓ Ensuring data is processed through functions
    """)
    
    # Note: Required() may not be available in all versions
    # Check your SK version for this feature
    
    
    # ====================================================================
    # STRATEGY 4: None (No Functions)
    # ====================================================================
    print("\n🚫 STRATEGY 4: No Function Calling")
    print("-" * 60)
    
    print("""
No Function Calling:
  - Agent cannot call any functions
  - Pure text response
  - Even if functions are available in kernel
  
Use when:
  ✓ You want simple question-answer
  ✓ Testing without function calls
  ✓ Specific contexts where functions aren't needed
    """)
    
    settings_none = AzureChatPromptExecutionSettings()
    # Don't set function_choice_behavior or set to None
    
    agent_none = ChatCompletionAgent(
        kernel=kernel,
        name="NoFunctionAgent",
        instructions="Answer questions about weather.",
        arguments=KernelArguments(settings=settings_none)
    )
    
    print("✓ Agent without function calling created")
    
    
    # ====================================================================
    # COMPARISON TEST
    # ====================================================================
    print("\n📊 COMPARING STRATEGIES")
    print("-" * 60)
    
    if os.getenv("AZURE_OPENAI_API_KEY"):
        question = "What's the weather in Seattle?"
        print(f"\nQuestion: '{question}'")
        print("\n" + "-"*60)
        
        try:
            # Auto (will call function)
            print("\n1. Auto Strategy:")
            response = await agent_auto.invoke(question)
            print(f"   Response: {response.content[:80]}...")
            
            # Filtered (will call get_weather, not get_forecast)
            print("\n2. Filtered Strategy:")
            response = await agent_filtered.invoke(question)
            print(f"   Response: {response.content[:80]}...")
            
            # No functions (will NOT call function)
            print("\n3. No Functions Strategy:")
            response = await agent_none.invoke(question)
            print(f"   Response: {response.content[:80]}...")
            
        except Exception as e:
            print(f"   Error: {e}")
    else:
        print("\n⚠️ Set API keys to see live comparison")
    
    
    # ====================================================================
    # WHEN TO USE EACH STRATEGY
    # ====================================================================
    print("\n" + "="*60)
    print("📋 WHEN TO USE EACH STRATEGY")
    print("="*60)
    
    print("""
FunctionChoiceBehavior.Auto():
  ✓ General purpose agents
  ✓ When functions are optional tools
  ✓ When agent should decide
  
FunctionChoiceBehavior.Auto(filters={...}):
  ✓ Limit function choices
  ✓ Improve accuracy
  ✓ Context-specific function sets
  
FunctionChoiceBehavior.Required():
  ✓ Structured output workflows
  ✓ Always need function result
  ✓ Data processing pipelines
  
No function_choice_behavior:
  ✓ Simple Q&A
  ✓ No tool usage needed
  ✓ Pure conversation
    """)
    
    
    # ====================================================================
    # KEY TAKEAWAYS
    # ====================================================================
    print("\n" + "="*60)
    print("✅ KEY TAKEAWAYS")
    print("="*60)
    print("""
1. FunctionChoiceBehavior controls how agents use functions
2. Auto() lets agent decide (most flexible)
3. Auto(filters={...}) limits available functions
4. Required() forces function calls
5. No behavior = no function calling
6. Choose strategy based on your use case

Next: Learn about managing conversation history!
    """)


if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════════════════════╗
║        SEMANTIC KERNEL - LEVEL 2: INTERMEDIATE             ║
║         Lesson 5: Advanced Function Calling                ║
╚════════════════════════════════════════════════════════════╝
    """)
    
    asyncio.run(main())
    
    print("\n✨ Great! You understand function calling strategies.")
    print("📖 Next: Run 06_chat_history.py to learn about conversation management!\n")


