"""
================================================================================
02 - Running Agent
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ How to run an agent (run vs run_stream)
✓ Getting responses
✓ Streaming vs non-streaming
✓ Understanding AgentThread basics

CONCEPTS COVERED:
----------------
- agent.run() method
- agent.run_stream() method
- Response objects
- Basic threading

TIME: 15 minutes | DIFFICULTY: ⭐

================================================================================
"""

import asyncio
import os
from azure.identity.aio import AzureCliCredential


# ============================================================================
# CONCEPT 1: Two Ways to Run an Agent
# ============================================================================
"""
Agent Framework gives you TWO ways to run agents:

1. run() - Get the complete response at once
   • Simple
   • Wait for full response
   • Good for: batch processing, simple bots

2. run_stream() - Get response in chunks as it's generated
   • Real-time
   • Chunks arrive as AI thinks
   • Good for: chat UIs, better UX

Both are async (use await)!
"""


# ============================================================================
# EXAMPLE 1: Using run() - Simple Response
# ============================================================================

async def example_1_basic_run():
    """
    The simplest way to get a response from an agent.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Using run() - Complete Response")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("⚠️  Skipping (environment variables not set)")
        return
    
    # -----------------------------------------------------------------------
    # Import and create agent
    # -----------------------------------------------------------------------
    from agent_framework.azure import AzureOpenAIChatClient
    
    async with AzureCliCredential() as credential:
        agent = AzureOpenAIChatClient(
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            credential=credential,
            ai_model_id=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini")
        ).create_agent(
            instructions="You are a helpful assistant. Be concise."
        )
        
        # -----------------------------------------------------------------------
        # STEP 1: Run the agent with run()
        # -----------------------------------------------------------------------
        print("\n🤖 Asking: 'What is Python in one sentence?'")
        print("-" * 70)
        
        result = await agent.run("What is Python in one sentence?")
        
        # -----------------------------------------------------------------------
        # STEP 2: Get the response text
        # -----------------------------------------------------------------------
        print(f"Agent: {result.text}")
        print("-" * 70)
        
        print("\n📊 What happened:")
        print("   1. agent.run() sent question to LLM")
        print("   2. Waited for COMPLETE response")
        print("   3. Returned result object")
        print("   4. result.text contains the answer")
        
        print("\n💡 Use run() when:")
        print("   • You don't need real-time streaming")
        print("   • Batch processing")
        print("   • Simple scripts")


# ============================================================================
# EXAMPLE 2: Using run_stream() - Real-time Response
# ============================================================================

async def example_2_streaming():
    """
    Stream responses in real-time as they're generated.
    Better user experience!
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Using run_stream() - Real-time Streaming")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("⚠️  Skipping (environment variables not set)")
        return
    
    from agent_framework.azure import AzureOpenAIChatClient
    
    async with AzureCliCredential() as credential:
        agent = AzureOpenAIChatClient(
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            credential=credential,
            ai_model_id=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini")
        ).create_agent(
            instructions="You are a helpful assistant."
        )
        
        # -----------------------------------------------------------------------
        # Use run_stream() for real-time responses
        # -----------------------------------------------------------------------
        print("\n🤖 Asking: 'List 3 benefits of AI in one sentence each.'")
        print("-" * 70)
        print("Agent: ", end="", flush=True)
        
        # Iterate through chunks as they arrive
        async for chunk in agent.run_stream("List 3 benefits of AI in one sentence each."):
            if chunk.text:
                print(chunk.text, end="", flush=True)
        
        print("\n" + "-" * 70)
        
        print("\n📊 What happened:")
        print("   1. agent.run_stream() started streaming")
        print("   2. Chunks arrived in real-time")
        print("   3. We printed each chunk immediately")
        print("   4. User sees response appear word-by-word!")
        
        print("\n💡 Use run_stream() when:")
        print("   • Building chat interfaces")
        print("   • Want better UX (see response forming)")
        print("   • Long responses")


# ============================================================================
# EXAMPLE 3: Understanding Response Objects
# ============================================================================

async def example_3_response_objects():
    """
    Explore what you get back from the agent.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Understanding Response Objects")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("⚠️  Skipping (environment variables not set)")
        return
    
    from agent_framework.azure import AzureOpenAIChatClient
    
    async with AzureCliCredential() as credential:
        agent = AzureOpenAIChatClient(
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            credential=credential,
            ai_model_id=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini")
        ).create_agent(
            instructions="You are helpful. Be very brief."
        )
        
        # -----------------------------------------------------------------------
        # Get response and inspect it
        # -----------------------------------------------------------------------
        result = await agent.run("Say hello")
        
        print("✅ Response received!")
        print(f"\n📦 Response object has:")
        print(f"   .text     = {result.text}")
        print(f"   .messages = {len(result.messages)} message(s)")
        
        print("\n💡 Most common usage:")
        print("   response = await agent.run('...')")
        print("   print(response.text)  ← The AI's answer!")


# ============================================================================
# EXAMPLE 4: Basic AgentThread (Preview)
# ============================================================================

async def example_4_basic_thread():
    """
    Introduction to threads (we'll cover this more in lesson 04).
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Basic AgentThread (Preview)")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("⚠️  Skipping (environment variables not set)")
        return
    
    from agent_framework.azure import AzureOpenAIChatClient
    
    async with AzureCliCredential() as credential:
        agent = AzureOpenAIChatClient(
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            credential=credential,
            ai_model_id=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini")
        ).create_agent(
            instructions="You are helpful."
        )
        
        # -----------------------------------------------------------------------
        # Create a thread (conversation container)
        # -----------------------------------------------------------------------
        thread = agent.get_new_thread()
        
        print("✅ Created an AgentThread")
        print("\n💡 What is a thread?")
        print("   • Container for a conversation")
        print("   • Remembers message history")
        print("   • Like a chat session")
        print("\n   We'll explore this more in lesson 04!")


# ============================================================================
# EXAMPLE 5: Error Handling
# ============================================================================

async def example_5_error_handling():
    """
    How to handle errors gracefully.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Error Handling")
    print("="*70)
    
    print("\n📋 COMMON ERRORS:")
    print("""
    1️⃣  Missing Environment Variables
        Error: Endpoint not set
        Fix: Set AZURE_OPENAI_ENDPOINT
    
    2️⃣  Authentication Issues
        Error: Unauthorized
        Fix: Run 'az login'
    
    3️⃣  Wrong Model Name
        Error: Deployment not found
        Fix: Check AZURE_OPENAI_DEPLOYMENT_NAME
    
    4️⃣  Network Issues
        Error: Connection timeout
        Fix: Check internet connection
    """)
    
    print("\n💡 BEST PRACTICE:")
    print("""
    try:
        result = await agent.run("Hello")
        print(result.text)
    except Exception as e:
        print(f"Error: {e}")
        # Handle error appropriately
    """)


# ============================================================================
# EXAMPLE 6: Putting It All Together
# ============================================================================

async def example_6_complete_example():
    """
    A complete, production-ready example.
    """
    print("\n" + "="*70)
    print("EXAMPLE 6: Complete Production Example")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("⚠️  Skipping (environment variables not set)")
        print("\n🎯 Here's the complete pattern:")
        print("""
        from agent_framework.azure import AzureOpenAIChatClient
        from azure.identity.aio import AzureCliCredential
        
        async def main():
            try:
                async with AzureCliCredential() as credential:
                    # Create agent
                    agent = AzureOpenAIChatClient(
                        endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
                        credential=credential,
                        ai_model_id="gpt-4o-mini"
                    ).create_agent(
                        name="ProductionAgent",
                        instructions="You are a helpful assistant."
                    )
                    
                    # Get streaming response
                    print("Agent: ", end="", flush=True)
                    async for chunk in agent.run_stream("Hello!"):
                        if chunk.text:
                            print(chunk.text, end="", flush=True)
                    print()
                    
            except Exception as e:
                print(f"Error: {e}")
        
        asyncio.run(main())
        """)
        return
    
    from agent_framework.azure import AzureOpenAIChatClient
    
    try:
        async with AzureCliCredential() as credential:
            agent = AzureOpenAIChatClient(
                endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
                credential=credential,
                ai_model_id=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini")
            ).create_agent(
                name="ProductionAgent",
                instructions="You are a helpful, professional assistant."
            )
            
            print("✅ Production-ready agent created!")
            print("\n🔄 Running with streaming...")
            print("-" * 70)
            print("Agent: ", end="", flush=True)
            
            async for chunk in agent.run_stream("Explain AI in one friendly sentence."):
                if chunk.text:
                    print(chunk.text, end="", flush=True)
            
            print("\n" + "-" * 70)
            print("✅ Complete!")
            
    except Exception as e:
        print(f"❌ Error: {e}")


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("02 - RUNNING AGENT")
    print("Learning how to execute agents")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("\n⚠️  Note: Some examples need environment variables")
        print("Run 'az login' and set these:")
        print("  set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/")
        print("  set AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o-mini\n")
    
    await example_1_basic_run()
    await example_2_streaming()
    await example_3_response_objects()
    await example_4_basic_thread()
    await example_5_error_handling()
    await example_6_complete_example()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ run() for complete responses
    ✅ run_stream() for real-time streaming
    ✅ result.text to get the answer
    ✅ Basic error handling
    ✅ Production-ready patterns
    
    📝 NEXT STEPS:
    ✓ Run: python 02_running_agent.py
    ✓ Experiment: Try both run() and run_stream()
    ✓ Next lesson: 03_function_tools.py
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

