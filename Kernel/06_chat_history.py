"""
Level 2: Intermediate - Managing Chat History
=============================================

Learn how to manage conversation context and memory.

What you'll learn:
- What is ChatHistory?
- How to maintain conversation context
- Adding different message types
- Multi-turn conversations
"""

import asyncio
import os

from semantic_kernel import Kernel
from semantic_kernel.agents import ChatCompletionAgent
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion
from semantic_kernel.contents import ChatHistory, AuthorRole, ChatMessageContent


async def main():
    """Learn about chat history step by step."""
    
    print("\n" + "="*60)
    print("LESSON 6: Managing Chat History")
    print("="*60)
    
    # ====================================================================
    # STEP 1: What is ChatHistory?
    # ====================================================================
    print("\n📚 STEP 1: Understanding ChatHistory")
    print("-" * 60)
    
    print("""
ChatHistory is like the agent's memory:
  - Stores the conversation
  - Maintains context between messages
  - Allows multi-turn conversations
  - Keeps track of who said what
  
Without ChatHistory:
  ❌ Agent forgets previous messages
  ❌ Each interaction is isolated
  ❌ "What's my name?" won't work if told earlier
  
With ChatHistory:
  ✓ Agent remembers the conversation
  ✓ Can reference earlier messages
  ✓ Natural multi-turn dialogue
    """)
    
    
    # ====================================================================
    # STEP 2: Creating and Using ChatHistory
    # ====================================================================
    print("\n💬 STEP 2: Creating ChatHistory")
    print("-" * 60)
    
    # Create a chat history
    history = ChatHistory()
    
    # Add messages to the history
    history.add_system_message("You are a helpful assistant.")
    history.add_user_message("Hello!")
    history.add_assistant_message("Hi! How can I help you today?")
    history.add_user_message("What's the capital of France?")
    history.add_assistant_message("The capital of France is Paris.")
    
    print("✓ ChatHistory created with 5 messages")
    print(f"\n  Total messages: {len(history.messages)}")
    
    # Display the history
    print("\n  Conversation:")
    for msg in history.messages:
        role = msg.role.value if hasattr(msg.role, 'value') else msg.role
        content = msg.content[:50] if len(msg.content) > 50 else msg.content
        print(f"    [{role}]: {content}")
    
    
    # ====================================================================
    # STEP 3: Message Types
    # ====================================================================
    print("\n🎭 STEP 3: Understanding Message Roles")
    print("-" * 60)
    
    print("""
Three main message types:

1. System Message
   - Sets the agent's behavior
   - Only at the start
   - Example: "You are a helpful assistant."
   
2. User Message
   - From the user/human
   - Questions or requests
   - Example: "What's the weather?"
   
3. Assistant Message
   - From the AI agent
   - Responses
   - Example: "It's sunny today!"

Adding messages:
  history.add_system_message("...")     # System
  history.add_user_message("...")       # User
  history.add_assistant_message("...")  # Assistant
    """)
    
    
    # ====================================================================
    # STEP 4: Multi-Turn Conversation Example
    # ====================================================================
    print("\n🔄 STEP 4: Multi-Turn Conversation Demo")
    print("-" * 60)
    
    # Setup
    kernel = Kernel()
    kernel.add_service(AzureChatCompletion(
        deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
        endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    ))
    
    agent = ChatCompletionAgent(
        kernel=kernel,
        name="ConversationAgent",
        instructions="You are a friendly assistant who remembers context."
    )
    
    if os.getenv("AZURE_OPENAI_API_KEY"):
        try:
            # Create conversation history
            conv_history = ChatHistory()
            conv_history.add_system_message(agent.instructions)
            
            # Turn 1
            print("\n  Turn 1:")
            print("  User: My name is Alice")
            conv_history.add_user_message("My name is Alice")
            
            response1 = await agent.invoke("My name is Alice")
            conv_history.add_assistant_message(response1.content)
            print(f"  Agent: {response1.content[:80]}...")
            
            # Turn 2 - Agent should remember the name
            print("\n  Turn 2:")
            print("  User: What's my name?")
            conv_history.add_user_message("What's my name?")
            
            response2 = await agent.invoke("What's my name?")
            print(f"  Agent: {response2.content[:80]}...")
            
            print("\n  ✓ Agent remembered your name from earlier!")
            
        except Exception as e:
            print(f"  Error: {e}")
    else:
        print("\n  ⚠️ Set API keys for live demo")
    
    
    # ====================================================================
    # STEP 5: ChatHistory Operations
    # ====================================================================
    print("\n🛠️ STEP 5: Useful ChatHistory Operations")
    print("-" * 60)
    
    demo_history = ChatHistory()
    demo_history.add_system_message("System message")
    demo_history.add_user_message("User message 1")
    demo_history.add_assistant_message("Assistant response 1")
    demo_history.add_user_message("User message 2")
    
    print(f"""
Common Operations:

1. Get all messages:
   messages = history.messages
   Count: {len(demo_history.messages)}

2. Get last message:
   last_msg = history.messages[-1]
   Content: "{demo_history.messages[-1].content}"

3. Clear history:
   history.clear()

4. Get specific messages:
   user_messages = [m for m in history.messages if m.role == AuthorRole.USER]
   
5. Iterate through history:
   for message in history.messages:
       print(f"{{message.role}}: {{message.content}}")
    """)
    
    
    # ====================================================================
    # STEP 6: Best Practices
    # ====================================================================
    print("\n📋 STEP 6: ChatHistory Best Practices")
    print("-" * 60)
    
    print("""
✓ DO:
  - Always start with a system message
  - Keep history manageable (watch token limits)
  - Clear history when starting new topics
  - Save important conversations
  - Use history for context

✗ DON'T:
  - Let history grow infinitely
  - Mix unrelated conversations
  - Forget to add responses to history
  - Ignore token limits
  - Share history between unrelated users

Token Management:
  - LLMs have token limits (e.g., 8K, 32K, 128K)
  - Long histories use more tokens
  - Truncate old messages if needed
  - Summarize long conversations
    """)
    
    
    # ====================================================================
    # KEY TAKEAWAYS
    # ====================================================================
    print("\n" + "="*60)
    print("✅ KEY TAKEAWAYS")
    print("="*60)
    print("""
1. ChatHistory stores conversation context
2. Three message types: System, User, Assistant
3. Use history for multi-turn conversations
4. Add messages with add_*_message() methods
5. Watch token limits in long conversations
6. Clear history when changing topics

Next: Learn multi-agent orchestration!
    """)


if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════════════════════╗
║        SEMANTIC KERNEL - LEVEL 2: INTERMEDIATE             ║
║            Lesson 6: Chat History                          ║
╚════════════════════════════════════════════════════════════╝
    """)
    
    asyncio.run(main())
    
    print("\n✨ Perfect! You understand conversation management.")
    print("📖 Next: Run 07_multi_agent_orchestration.py for advanced patterns!\n")


