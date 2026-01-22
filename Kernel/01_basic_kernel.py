"""
Level 1: Basics - Creating Your First Kernel
============================================

The Kernel is the foundation of Semantic Kernel.
Think of it as the "brain" that coordinates everything.

What you'll learn:
- What is a Kernel?
- How to create a Kernel
- How to add AI services to it
- Why the Kernel is important
"""

import asyncio
import os
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion


async def main():
    """Learn about the Kernel step by step."""
    
    print("\n" + "="*60)
    print("LESSON 1: Creating Your First Kernel")
    print("="*60)
    
    # ====================================================================
    # STEP 1: Create an empty Kernel
    # ====================================================================
    print("\n📦 STEP 1: Creating an empty Kernel")
    print("-" * 60)
    
    # This is the simplest way to create a kernel
    kernel = Kernel()
    
    print("✓ Kernel created!")
    print(f"  Type: {type(kernel)}")
    print(f"  Services: {len(kernel.services)} (empty for now)")
    print(f"  Plugins: {len(kernel.plugins)} (empty for now)")
    
    
    # ====================================================================
    # STEP 2: Add an AI Service to the Kernel
    # ====================================================================
    print("\n🤖 STEP 2: Adding an AI Service")
    print("-" * 60)
    
    # The kernel needs an AI service to work with
    # Let's add Azure OpenAI
    service = AzureChatCompletion(
        deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
        endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    )
    
    # Add the service to the kernel
    kernel.add_service(service)
    
    print("✓ AI Service added!")
    print(f"  Services: {len(kernel.services)}")
    print(f"  Service Type: {type(service).__name__}")
    
    
    # ====================================================================
    # STEP 3: Understanding What the Kernel Does
    # ====================================================================
    print("\n💡 STEP 3: What Does the Kernel Do?")
    print("-" * 60)
    
    print("""
The Kernel is like a central hub that:
  1. Manages AI services (like the one we just added)
  2. Registers plugins (tools/functions)
  3. Provides context for execution
  4. Coordinates between agents, services, and plugins
  
Think of it as:
  - A service container
  - A plugin registry
  - An execution context
  - A resource manager
  
Without a Kernel, agents can't:
  - Access AI services
  - Use plugins
  - Share resources
    """)
    
    
    # ====================================================================
    # STEP 4: The Kernel Pattern
    # ====================================================================
    print("\n🎯 STEP 4: The Common Pattern")
    print("-" * 60)
    
    print("""
Most Semantic Kernel code follows this pattern:

1. Create Kernel
   kernel = Kernel()

2. Add Services
   kernel.add_service(AzureChatCompletion(...))

3. Add Plugins (optional)
   kernel.add_plugin(MyPlugin(), "PluginName")

4. Create Agents or use the kernel
   agent = ChatCompletionAgent(kernel=kernel, ...)

5. Use it!
   response = await agent.invoke("Hello!")
    """)
    
    
    # ====================================================================
    # KEY TAKEAWAYS
    # ====================================================================
    print("\n" + "="*60)
    print("✅ KEY TAKEAWAYS")
    print("="*60)
    print("""
1. The Kernel is the FOUNDATION of Semantic Kernel
2. You create it with: kernel = Kernel()
3. Add AI services with: kernel.add_service(...)
4. The Kernel manages services, plugins, and resources
5. Almost everything in SK needs a Kernel

Next: Learn how to create an agent using the kernel!
    """)


if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════════════════════╗
║          SEMANTIC KERNEL - LEVEL 1: BASICS                 ║
║                  Lesson 1: The Kernel                      ║
╚════════════════════════════════════════════════════════════╝
    """)
    
    asyncio.run(main())
    
    print("\n✨ Great! You understand the Kernel now.")
    print("📖 Next: Run 02_basic_agent.py to create your first agent!\n")


