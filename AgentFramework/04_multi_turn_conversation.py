"""
================================================================================
04 - Multi-Turn Conversation
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ What is an AgentThread?
✓ How to maintain conversation context
✓ Multi-turn conversations
✓ Thread serialization and persistence
✓ Multiple independent conversations

CONCEPTS COVERED:
----------------
- AgentThread concept
- get_new_thread() method
- Thread persistence
- Conversation context
- Multiple conversations

TIME: 25 minutes | DIFFICULTY: ⭐⭐

================================================================================
"""

import asyncio
import os
from azure.identity.aio import AzureCliCredential


# ============================================================================
# CONCEPT 1: What is an AgentThread?
# ============================================================================
"""
AgentThread = Container for ONE conversation

Think of it like:
- A phone call (one conversation)
- A chat session (one conversation)
- An email thread (one conversation)

WITHOUT thread:
  User: "My name is Alice"
  Agent: "Hello Alice!"
  User: "What's my name?"
  Agent: "I don't know" ← NO MEMORY!

WITH thread:
  User: "My name is Alice"
  Agent: "Hello Alice!"
  User: "What's my name?"
  Agent: "Your name is Alice!" ← HAS MEMORY! ✓

The thread REMEMBERS the conversation!
"""


# ============================================================================
# EXAMPLE 1: Single-Turn (No Thread)
# ============================================================================

async def example_1_no_thread():
    """
    Running agent without a thread - no memory.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: No Thread (No Memory)")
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
            instructions="You are helpful. Remember what users tell you."
        )
        
        # -----------------------------------------------------------------------
        # Call 1: Tell the agent something
        # -----------------------------------------------------------------------
        print("\n💬 Turn 1:")
        result1 = await agent.run("My favorite color is blue.")
        print(f"Agent: {result1.text}")
        
        # -----------------------------------------------------------------------
        # Call 2: Ask about it (NO THREAD = NO MEMORY!)
        # -----------------------------------------------------------------------
        print("\n💬 Turn 2:")
        result2 = await agent.run("What's my favorite color?")
        print(f"Agent: {result2.text}")
        
        print("\n❌ Problem: Agent doesn't remember!")
        print("   Each call is independent without a thread")


# ============================================================================
# EXAMPLE 2: Multi-Turn with Thread
# ============================================================================

async def example_2_with_thread():
    """
    Using a thread to maintain conversation context.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: With Thread (Has Memory)")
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
            instructions="You are helpful. Remember what users tell you."
        )
        
        # -----------------------------------------------------------------------
        # STEP 1: Create a thread
        # -----------------------------------------------------------------------
        thread = agent.get_new_thread()
        print("✅ Created AgentThread")
        
        # -----------------------------------------------------------------------
        # Turn 1: Tell the agent something
        # -----------------------------------------------------------------------
        print("\n💬 Turn 1:")
        result1 = await agent.run("My favorite color is blue.", thread=thread)
        print(f"Agent: {result1.text}")
        
        # -----------------------------------------------------------------------
        # Turn 2: Ask about it (WITH THREAD = HAS MEMORY!)
        # -----------------------------------------------------------------------
        print("\n💬 Turn 2:")
        result2 = await agent.run("What's my favorite color?", thread=thread)
        print(f"Agent: {result2.text}")
        
        # -----------------------------------------------------------------------
        # Turn 3: Another follow-up
        # -----------------------------------------------------------------------
        print("\n💬 Turn 3:")
        result3 = await agent.run("Do I like red or blue better?", thread=thread)
        print(f"Agent: {result3.text}")
        
        print("\n✅ Success: Agent remembers the conversation!")
        print("   The thread stores all message history")


# ============================================================================
# EXAMPLE 3: Multiple Independent Conversations
# ============================================================================

async def example_3_multiple_threads():
    """
    One agent, multiple independent conversations.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Multiple Independent Conversations")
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
            instructions="You are helpful. Remember what users tell you."
        )
        
        # -----------------------------------------------------------------------
        # Create two separate threads (two conversations)
        # -----------------------------------------------------------------------
        thread_alice = agent.get_new_thread()
        thread_bob = agent.get_new_thread()
        
        print("✅ Created 2 separate threads (conversations)")
        
        # -----------------------------------------------------------------------
        # Conversation 1: Alice
        # -----------------------------------------------------------------------
        print("\n💬 Conversation with Alice:")
        print("-" * 70)
        
        result = await agent.run("My name is Alice.", thread=thread_alice)
        print(f"Agent: {result.text}")
        
        result = await agent.run("What's my name?", thread=thread_alice)
        print(f"Agent: {result.text}")
        
        # -----------------------------------------------------------------------
        # Conversation 2: Bob (independent!)
        # -----------------------------------------------------------------------
        print("\n💬 Conversation with Bob:")
        print("-" * 70)
        
        result = await agent.run("My name is Bob.", thread=thread_bob)
        print(f"Agent: {result.text}")
        
        result = await agent.run("What's my name?", thread=thread_bob)
        print(f"Agent: {result.text}")
        
        print("\n✅ Each thread maintains its own conversation!")
        print("   Thread 1 (Alice) and Thread 2 (Bob) are independent")


# ============================================================================
# EXAMPLE 4: Thread Persistence (Preview)
# ============================================================================

def example_4_thread_persistence():
    """
    Understanding thread serialization (we'll cover more in advanced lessons).
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Thread Persistence (Preview)")
    print("="*70)
    
    print("""
    Threads can be SAVED and LOADED!
    
    Use cases:
    ✓ Save conversation to database
    ✓ Resume conversation after server restart
    ✓ Share conversation across servers
    ✓ Long-running conversations
    
    Pattern:
    
        # Save thread
        serialized = await thread.serialize()
        save_to_database(serialized)  # Your code
        
        # Later... load thread
        loaded = load_from_database()  # Your code
        thread = await agent.deserialize_thread(loaded)
        
        # Continue conversation!
        result = await agent.run("Continue our chat", thread=thread)
    
    We'll explore this more in advanced lessons!
    """)


# ============================================================================
# EXAMPLE 5: Comparison with Other Frameworks
# ============================================================================

def example_5_comparison():
    """
    Compare thread/history patterns.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Framework Comparison - Conversation Memory")
    print("="*70)
    
    print("\n📊 MANAGING CONVERSATION CONTEXT:")
    print("\n" + "-"*70)
    print("SEMANTIC KERNEL:")
    print("-"*70)
    print("""
    from semantic_kernel.contents import ChatHistory
    
    history = ChatHistory()
    history.add_user_message("Hello")
    response = await agent.invoke(history=history)
    # Manual history management
    """)
    
    print("\n" + "-"*70)
    print("AUTOGEN:")
    print("-"*70)
    print("""
    # History is automatic in conversations
    user_proxy.initiate_chat(assistant, message="Hello")
    # AutoGen manages it internally
    """)
    
    print("\n" + "-"*70)
    print("AGENT FRAMEWORK:")
    print("-"*70)
    print("""
    thread = agent.get_new_thread()
    result = await agent.run("Hello", thread=thread)
    # Clean thread-based approach
    """)
    
    print("\n💡 Each framework handles memory differently!")
    print("   Agent Framework uses clean 'thread' concept")


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("04 - MULTI-TURN CONVERSATION")
    print("Learning conversation memory")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("\n⚠️  Note: Examples need environment variables\n")
    
    await example_1_no_thread()
    await example_2_with_thread()
    await example_3_multiple_threads()
    example_4_thread_persistence()
    example_5_comparison()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ AgentThread = conversation container
    ✅ get_new_thread() creates new conversation
    ✅ Pass thread to run() for memory
    ✅ One agent can have multiple threads
    ✅ Threads can be serialized and persisted
    ✅ Clean, simple memory management
    
    📝 NEXT STEPS:
    ✓ Run: python 04_multi_turn_conversation.py
    ✓ Experiment: Create multiple conversations
    ✓ Next lesson: 05_streaming_responses.py
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

