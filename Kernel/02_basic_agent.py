"""
Level 1: Basics - Creating Your First Agent
===========================================

Now that you understand the Kernel, let's create an agent!

What you'll learn:
- What is an Agent?
- How to create a ChatCompletionAgent
- How to use instructions
- How to get a response
"""

import asyncio
import os
from semantic_kernel import Kernel
from semantic_kernel.agents import ChatCompletionAgent
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion


async def main():
    """Learn about agents step by step."""
    
    print("\n" + "="*60)
    print("LESSON 2: Creating Your First Agent")
    print("="*60)
    
    # ====================================================================
    # STEP 1: Set up the Kernel (review from lesson 1)
    # ====================================================================
    print("\n📦 STEP 1: Setting up the Kernel")
    print("-" * 60)
    
    kernel = Kernel()
    kernel.add_service(AzureChatCompletion(
        deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
        endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    ))
    
    print("✓ Kernel ready with AI service")
    
    
    # ====================================================================
    # STEP 2: Create Your First Agent
    # ====================================================================
    print("\n🤖 STEP 2: Creating a ChatCompletionAgent")
    print("-" * 60)
    
    # An agent needs:
    # 1. A kernel (to access AI services)
    # 2. A name (to identify it)
    # 3. Instructions (to tell it what to do)
    
    agent = ChatCompletionAgent(
        kernel=kernel,
        name="HelperAgent",
        instructions="You are a helpful assistant that explains things simply."
    )
    
    print("✓ Agent created!")
    print(f"  Name: {agent.name}")
    print(f"  Instructions: {agent.instructions}")
    
    
    # ====================================================================
    # STEP 3: Understanding Instructions
    # ====================================================================
    print("\n💡 STEP 3: What Are Instructions?")
    print("-" * 60)
    
    print("""
Instructions tell the agent:
  - What its role is
  - How it should behave
  - What style to use
  
Examples of good instructions:
  ✓ "You are a helpful coding assistant."
  ✓ "You are an expert in Python. Explain concepts clearly."
  ✓ "You are a friendly teacher. Use simple language."
  
Bad instructions:
  ✗ "Be smart" (too vague)
  ✗ "" (empty - no guidance)
    """)
    
    
    # ====================================================================
    # STEP 4: Test Your Agent (if API keys are set)
    # ====================================================================
    print("\n🚀 STEP 4: Testing the Agent")
    print("-" * 60)
    
    if os.getenv("AZURE_OPENAI_API_KEY"):
        try:
            print("\nAsking: 'What is 2+2?'")
            
            # This is how you use an agent - just invoke it with a message
            response = await agent.invoke("What is 2+2?")
            
            print(f"\n✓ Agent Response:")
            print(f"  {response.content}")
            
        except Exception as e:
            print(f"⚠️ Error: {e}")
            print("  (Make sure your API key and endpoint are correct)")
    else:
        print("⚠️ API keys not set - skipping live test")
        print("  Set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY to test")
    
    
    # ====================================================================
    # STEP 5: Different Ways to Create Agents
    # ====================================================================
    print("\n🎯 STEP 5: Alternative Agent Creation Methods")
    print("-" * 60)
    
    print("""
You can create agents in 3 ways:

Method 1: With Kernel (what we just did)
  agent = ChatCompletionAgent(
      kernel=kernel,
      name="Agent",
      instructions="..."
  )

Method 2: Direct service (no kernel needed)
  agent = ChatCompletionAgent(
      service=AzureChatCompletion(...),
      name="Agent",
      instructions="..."
  )

Method 3: With plugins (we'll learn this next)
  agent = ChatCompletionAgent(
      kernel=kernel,
      name="Agent",
      instructions="...",
      plugins=[MyPlugin()]
  )
    """)
    
    
    # ====================================================================
    # KEY TAKEAWAYS
    # ====================================================================
    print("\n" + "="*60)
    print("✅ KEY TAKEAWAYS")
    print("="*60)
    print("""
1. Agents are AI entities that perform tasks autonomously
2. ChatCompletionAgent is the most common agent type
3. Every agent needs:
   - A kernel (or direct service)
   - A name
   - Instructions
4. Use agent.invoke("message") to interact with it
5. Instructions guide the agent's behavior

Next: Learn how to give your agent tools (functions)!
    """)


if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════════════════════╗
║          SEMANTIC KERNEL - LEVEL 1: BASICS                 ║
║              Lesson 2: Your First Agent                    ║
╚════════════════════════════════════════════════════════════╝
    """)
    
    asyncio.run(main())
    
    print("\n✨ Excellent! You can create agents now.")
    print("📖 Next: Run 03_single_function.py to add tools to your agent!\n")


