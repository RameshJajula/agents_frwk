"""
Level 2: Intermediate - Working with Multiple Plugins
=====================================================

Now let's scale up! Learn to work with multiple plugins,
each with multiple functions.

What you'll learn:
- How to create plugins with multiple functions
- How to add multiple plugins to one kernel
- How agents choose which function to call
- Plugin organization best practices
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


async def main():
    """Learn about multiple plugins step by step."""
    
    print("\n" + "="*60)
    print("LESSON 4: Working with Multiple Plugins")
    print("="*60)
    
    # ====================================================================
    # STEP 1: Create Multiple Plugins
    # ====================================================================
    print("\n🔧 STEP 1: Creating Multiple Plugins")
    print("-" * 60)
    
    class MathPlugin:
        """Mathematical operations."""
        
        @kernel_function(description="Add two numbers")
        def add(self, a: Annotated[float, "First number"], 
                b: Annotated[float, "Second number"]) -> float:
            return a + b
        
        @kernel_function(description="Multiply two numbers")
        def multiply(self, a: Annotated[float, "First number"],
                    b: Annotated[float, "Second number"]) -> float:
            return a * b
        
        @kernel_function(description="Calculate percentage")
        def percentage(self, value: Annotated[float, "Value"],
                      percent: Annotated[float, "Percentage"]) -> float:
            return (value * percent) / 100
    
    
    class TextPlugin:
        """Text manipulation operations."""
        
        @kernel_function(description="Convert text to uppercase")
        def to_upper(self, text: Annotated[str, "Text to convert"]) -> str:
            return text.upper()
        
        @kernel_function(description="Count words in text")
        def count_words(self, text: Annotated[str, "Text to analyze"]) -> int:
            return len(text.split())
        
        @kernel_function(description="Reverse text")
        def reverse(self, text: Annotated[str, "Text to reverse"]) -> str:
            return text[::-1]
    
    
    class InfoPlugin:
        """Information and utility functions."""
        
        @kernel_function(description="Get current time")
        def get_time(self) -> str:
            from datetime import datetime
            return datetime.now().strftime("%H:%M:%S")
        
        @kernel_function(description="Get current date")
        def get_date(self) -> str:
            from datetime import datetime
            return datetime.now().strftime("%Y-%m-%d")
    
    print("""
✓ Created 3 plugins:

1. MathPlugin (3 functions)
   - add: Add two numbers
   - multiply: Multiply two numbers
   - percentage: Calculate percentage

2. TextPlugin (3 functions)
   - to_upper: Convert to uppercase
   - count_words: Count words
   - reverse: Reverse text

3. InfoPlugin (2 functions)
   - get_time: Get current time
   - get_date: Get current date

Total: 3 plugins, 8 functions
    """)
    
    
    # ====================================================================
    # STEP 2: Add All Plugins to Kernel
    # ====================================================================
    print("\n📦 STEP 2: Adding Multiple Plugins to Kernel")
    print("-" * 60)
    
    kernel = Kernel()
    kernel.add_service(AzureChatCompletion(
        deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
        endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    ))
    
    # Add all plugins
    kernel.add_plugin(MathPlugin(), plugin_name="Math")
    kernel.add_plugin(TextPlugin(), plugin_name="Text")
    kernel.add_plugin(InfoPlugin(), plugin_name="Info")
    
    print("✓ All plugins added!")
    print(f"  Total plugins: {len(kernel.plugins)}")
    print(f"  Plugin names: {', '.join(kernel.plugins.keys())}")
    
    # Show all functions
    print("\n  All available functions:")
    for plugin_name, plugin in kernel.plugins.items():
        functions = [f.name for f in plugin]
        print(f"    {plugin_name}: {', '.join(functions)}")
    
    
    # ====================================================================
    # STEP 3: How Agents Choose Functions
    # ====================================================================
    print("\n💡 STEP 3: How Does the Agent Choose?")
    print("-" * 60)
    
    print("""
When you have multiple plugins, the agent:

1. Reads all function descriptions
2. Understands what each function does
3. When you ask a question, it thinks:
   "Which function(s) do I need to answer this?"
4. Calls the appropriate function(s)
5. Uses the results to answer

Example decisions:
  - "What is 5 + 3?" → Math.add
  - "Convert HELLO to lowercase" → Might fail (no lowercase function!)
  - "What time is it?" → Info.get_time
  - "Count words in 'Hello World'" → Text.count_words
  - "What is 20% of 150?" → Math.percentage

The LLM is smart enough to:
  ✓ Pick the right function
  ✓ Extract parameters from your question
  ✓ Call multiple functions if needed
  ✓ Combine results
    """)
    
    
    # ====================================================================
    # STEP 4: Create Agent with All Plugins
    # ====================================================================
    print("\n🤖 STEP 4: Creating Multi-Tool Agent")
    print("-" * 60)
    
    settings = AzureChatPromptExecutionSettings()
    settings.function_choice_behavior = FunctionChoiceBehavior.Auto()
    
    agent = ChatCompletionAgent(
        kernel=kernel,
        name="MultiToolAgent",
        instructions="""
        You are a versatile assistant with math, text, and info tools.
        Use the appropriate tools to answer questions.
        """,
        arguments=KernelArguments(settings=settings)
    )
    
    print("✓ Agent created with 8 functions across 3 plugins!")
    
    
    # ====================================================================
    # STEP 5: Test Different Plugins
    # ====================================================================
    print("\n🚀 STEP 5: Testing Multiple Plugins")
    print("-" * 60)
    
    if os.getenv("AZURE_OPENAI_API_KEY"):
        test_questions = [
            "What is 15 times 4?",  # Should use Math.multiply
            "Count the words in 'Hello World Everyone'",  # Text.count_words
            "What time is it?",  # Info.get_time
        ]
        
        for question in test_questions:
            try:
                print(f"\n  Q: {question}")
                response = await agent.invoke(question)
                print(f"  A: {response.content[:100]}")
            except Exception as e:
                print(f"  Error: {e}")
    else:
        print("⚠️ Set API keys to test live")
    
    
    # ====================================================================
    # STEP 6: Plugin Organization Best Practices
    # ====================================================================
    print("\n📋 STEP 6: Plugin Organization Best Practices")
    print("-" * 60)
    
    print("""
Best Practices:

✓ DO:
  - Group related functions in one plugin
  - Use clear, descriptive plugin names
  - Write clear function descriptions
  - Keep functions focused (single responsibility)
  - Use meaningful parameter names

✗ DON'T:
  - Mix unrelated functions in one plugin
  - Use vague descriptions like "does stuff"
  - Create too many tiny plugins (organize logically)
  - Forget type annotations
  - Make functions too complex

Good Organization:
  MathPlugin: add, subtract, multiply, divide
  WeatherPlugin: get_current, get_forecast
  EmailPlugin: send, read, delete

Bad Organization:
  UtilsPlugin: add, send_email, get_weather
  Plugin1, Plugin2, Plugin3 (unclear names)
    """)
    
    
    # ====================================================================
    # KEY TAKEAWAYS
    # ====================================================================
    print("\n" + "="*60)
    print("✅ KEY TAKEAWAYS")
    print("="*60)
    print("""
1. You can add many plugins to one kernel
2. Each plugin can have multiple functions
3. Agent automatically chooses the right function
4. Clear descriptions help the agent choose correctly
5. Organize plugins logically by functionality
6. All plugins work together seamlessly

Next: Learn advanced function calling patterns!
    """)


if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════════════════════╗
║        SEMANTIC KERNEL - LEVEL 2: INTERMEDIATE             ║
║           Lesson 4: Multiple Plugins                       ║
╚════════════════════════════════════════════════════════════╝
    """)
    
    asyncio.run(main())
    
    print("\n✨ Excellent! You can now build multi-tool agents.")
    print("📖 Next: Run 05_function_calling.py for advanced patterns!\n")


