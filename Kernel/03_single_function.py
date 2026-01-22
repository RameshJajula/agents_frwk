"""
Level 1: Basics - Adding a Single Function
==========================================

Agents become powerful when they can use tools (functions).
Let's add a simple function to your agent!

What you'll learn:
- What is a Plugin?
- How to create a simple function
- The @kernel_function decorator
- How to enable function calling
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
    """Learn about functions step by step."""
    
    print("\n" + "="*60)
    print("LESSON 3: Adding a Function to Your Agent")
    print("="*60)
    
    # ====================================================================
    # STEP 1: Create a Simple Plugin with One Function
    # ====================================================================
    print("\n🔧 STEP 1: Creating a Plugin with a Function")
    print("-" * 60)
    
    class CalculatorPlugin:
        """A simple calculator plugin."""
        
        @kernel_function(description="Add two numbers together")
        def add(
            self,
            a: Annotated[int, "First number"],
            b: Annotated[int, "Second number"]
        ) -> Annotated[int, "The sum of a and b"]:
            """Add two numbers."""
            return a + b
    
    print("""
✓ Plugin created!

Let's break down the code:

1. Class: CalculatorPlugin
   - Plugins are just Python classes

2. Decorator: @kernel_function
   - Marks this as a function the agent can use
   - description: Tells the LLM what this function does

3. Type Annotations: Annotated[int, "Description"]
   - First part: The type (int, str, etc.)
   - Second part: Description for the LLM
   - Helps the LLM understand when to use this function

4. Function: add(a, b)
   - Just a normal Python function
   - Does the actual work
    """)
    
    
    # ====================================================================
    # STEP 2: Add the Plugin to the Kernel
    # ====================================================================
    print("\n📦 STEP 2: Adding Plugin to Kernel")
    print("-" * 60)
    
    kernel = Kernel()
    kernel.add_service(AzureChatCompletion(
        deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
        endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    ))
    
    # Add the plugin to the kernel
    kernel.add_plugin(
        CalculatorPlugin(),
        plugin_name="Calculator"
    )
    
    print("✓ Plugin added to kernel!")
    print(f"  Plugin name: Calculator")
    print(f"  Functions: add")
    
    
    # ====================================================================
    # STEP 3: Enable Automatic Function Calling
    # ====================================================================
    print("\n⚡ STEP 3: Enabling Function Calling")
    print("-" * 60)
    
    # Create settings for the AI service
    settings = AzureChatPromptExecutionSettings()
    
    # This tells the agent to automatically call functions
    settings.function_choice_behavior = FunctionChoiceBehavior.Auto()
    
    print("""
✓ Function calling enabled!

What does FunctionChoiceBehavior.Auto() do?
  - The LLM decides when to use functions
  - If it needs to add numbers, it calls our 'add' function
  - The function executes automatically
  - The result is given back to the LLM
  - The LLM uses the result in its response
    """)
    
    
    # ====================================================================
    # STEP 4: Create Agent with Function Calling
    # ====================================================================
    print("\n🤖 STEP 4: Creating Agent with Functions")
    print("-" * 60)
    
    agent = ChatCompletionAgent(
        kernel=kernel,
        name="MathAgent",
        instructions="You are a helpful math assistant. Use the calculator functions when needed.",
        arguments=KernelArguments(settings=settings)
    )
    
    print("✓ Agent created with function capabilities!")
    
    
    # ====================================================================
    # STEP 5: Test the Agent
    # ====================================================================
    print("\n🚀 STEP 5: Testing Function Calling")
    print("-" * 60)
    
    if os.getenv("AZURE_OPENAI_API_KEY"):
        try:
            # Ask a math question
            question = "What is 15 + 27?"
            print(f"\nAsking: '{question}'")
            
            response = await agent.invoke(question)
            
            print(f"\n✓ Agent Response:")
            print(f"  {response.content}")
            print("""
What happened behind the scenes:
  1. Agent received: "What is 15 + 27?"
  2. Agent thought: "I need to add numbers!"
  3. Agent called: add(15, 27)
  4. Function returned: 42
  5. Agent responded: "The answer is 42"
            """)
            
        except Exception as e:
            print(f"⚠️ Error: {e}")
    else:
        print("⚠️ API keys not set - skipping live test")
    
    
    # ====================================================================
    # STEP 6: How the @kernel_function Decorator Works
    # ====================================================================
    print("\n💡 STEP 6: Understanding @kernel_function")
    print("-" * 60)
    
    print("""
The @kernel_function decorator is magic! It:

1. Registers the function with Semantic Kernel
2. Extracts the description for the LLM
3. Parses type annotations
4. Generates a schema the LLM can understand
5. Makes the function callable by agents

Without @kernel_function:
  - Just a normal Python function
  - Agent can't discover it
  - Agent can't call it

With @kernel_function:
  - Agent knows it exists
  - Agent knows what it does
  - Agent can call it automatically
    """)
    
    
    # ====================================================================
    # KEY TAKEAWAYS
    # ====================================================================
    print("\n" + "="*60)
    print("✅ KEY TAKEAWAYS")
    print("="*60)
    print("""
1. Plugins are Python classes with @kernel_function methods
2. Use @kernel_function(description="...") to mark functions
3. Use Annotated[Type, "description"] for parameters
4. Add plugins with kernel.add_plugin(MyPlugin(), "Name")
5. Enable with FunctionChoiceBehavior.Auto()
6. Agent automatically decides when to call functions

Next: Learn how to work with multiple plugins!
    """)


if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════════════════════╗
║          SEMANTIC KERNEL - LEVEL 1: BASICS                 ║
║           Lesson 3: Adding a Function                      ║
╚════════════════════════════════════════════════════════════╝
    """)
    
    asyncio.run(main())
    
    print("\n✨ Amazing! Your agent can now use tools.")
    print("📖 Next: Run 04_multiple_plugins.py for more advanced plugins!\n")


