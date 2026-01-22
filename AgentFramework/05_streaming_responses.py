"""
================================================================================
05 - Streaming Responses
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ Deep dive into streaming
✓ Why streaming matters for UX
✓ Processing chunks efficiently
✓ Streaming with tools
✓ Best practices

CONCEPTS COVERED:
----------------
- run_stream() in detail
- Chunk processing
- Real-time UX patterns
- Streaming with function calls
- Production patterns

TIME: 20 minutes | DIFFICULTY: ⭐⭐

================================================================================
"""

import asyncio
import os
from typing import Annotated
from pydantic import Field
from azure.identity.aio import AzureCliCredential


# ============================================================================
# CONCEPT 1: Why Streaming?
# ============================================================================
"""
STREAMING = Show response as it's being generated

User Experience:

WITHOUT Streaming:
  User: "Write a story"
  [Wait... 5 seconds...]
  Agent: [Complete story appears]

WITH Streaming:
  User: "Write a story"
  Agent: "Once" → "upon" → "a" → "time" → ...
  [Words appear in real-time!]

Benefits:
✓ Better UX (feels responsive)
✓ User sees progress
✓ Can stop early if not what they want
✓ Feels more natural/conversational
"""


# ============================================================================
# EXAMPLE 1: Basic Streaming
# ============================================================================

async def example_1_basic_streaming():
    """
    Stream a simple response.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Basic Streaming")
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
        
        print("\n🔄 Streaming response...")
        print("-" * 70)
        print("Agent: ", end="", flush=True)
        
        # -----------------------------------------------------------------------
        # Stream the response
        # -----------------------------------------------------------------------
        async for chunk in agent.run_stream("Explain AI in 2 sentences."):
            if chunk.text:
                print(chunk.text, end="", flush=True)
        
        print("\n" + "-" * 70)
        print("✅ Response complete!")
        
        print("\n💡 Notice how the response appeared word-by-word!")


# ============================================================================
# EXAMPLE 2: Streaming with Tools
# ============================================================================

async def example_2_streaming_with_tools():
    """
    Streaming works with function tools too!
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Streaming with Tools")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("⚠️  Skipping (environment variables not set)")
        return
    
    from agent_framework.azure import AzureOpenAIChatClient
    
    # -----------------------------------------------------------------------
    # Define a tool
    # -----------------------------------------------------------------------
    def get_weather(
        city: Annotated[str, Field(description="City name")]
    ) -> str:
        """Get weather for a city."""
        return f"Weather in {city}: 22°C and sunny"
    
    # -----------------------------------------------------------------------
    # Create agent with tool
    # -----------------------------------------------------------------------
    async with AzureCliCredential() as credential:
        agent = AzureOpenAIChatClient(
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            credential=credential,
            ai_model_id=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini")
        ).create_agent(
            instructions="You are a weather assistant.",
            tools=get_weather
        )
        
        print("\n🔄 Streaming response with tool usage...")
        print("-" * 70)
        print("Agent: ", end="", flush=True)
        
        # -----------------------------------------------------------------------
        # Stream response (agent will call tool automatically)
        # -----------------------------------------------------------------------
        async for chunk in agent.run_stream("What's the weather in Tokyo?"):
            if chunk.text:
                print(chunk.text, end="", flush=True)
        
        print("\n" + "-" * 70)
        print("✅ Streaming works with tool calls too!")


# ============================================================================
# EXAMPLE 3: Production Streaming Pattern
# ============================================================================

async def example_3_production_pattern():
    """
    Best practice for production streaming.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Production Streaming Pattern")
    print("="*70)
    
    print("""
    💡 PRODUCTION PATTERN:
    
    async def stream_to_user(agent, question, thread=None):
        '''Stream agent response to user.'''
        collected_text = []
        
        try:
            async for chunk in agent.run_stream(question, thread=thread):
                if chunk.text:
                    # Send to UI immediately
                    print(chunk.text, end="", flush=True)
                    # Also collect for logging
                    collected_text.append(chunk.text)
            
            # Log complete response
            full_response = "".join(collected_text)
            log_to_database(full_response)
            
        except Exception as e:
            print(f"Error: {e}")
            # Handle error gracefully
    
    BENEFITS:
    ✓ Real-time user feedback
    ✓ Error handling
    ✓ Logging for analytics
    ✓ Production-ready
    """)


# ============================================================================
# EXAMPLE 4: Comparison
# ============================================================================

def example_4_comparison():
    """
    Compare streaming across frameworks.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Streaming Comparison")
    print("="*70)
    
    print("\n📊 STREAMING PATTERNS:")
    print("\n" + "-"*70)
    print("SEMANTIC KERNEL:")
    print("-"*70)
    print("""
    # Streaming built-in but more complex
    async for update in agent.invoke_stream(history):
        print(update.content, end="")
    """)
    
    print("\n" + "-"*70)
    print("AUTOGEN:")
    print("-"*70)
    print("""
    # No built-in streaming for conversations
    # Need to implement custom streaming
    """)
    
    print("\n" + "-"*70)
    print("AGENT FRAMEWORK:")
    print("-"*70)
    print("""
    # Simplest streaming!
    async for chunk in agent.run_stream(message):
        print(chunk.text, end="")
    """)
    
    print("\n💡 Agent Framework has the cleanest streaming API!")


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("05 - STREAMING RESPONSES")
    print("Learning real-time response streaming")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("\n⚠️  Note: Examples need environment variables\n")
    
    await example_1_basic_streaming()
    await example_2_streaming_with_tools()
    await example_3_production_pattern()
    example_4_comparison()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ run_stream() for real-time responses
    ✅ Chunks appear as AI generates them
    ✅ Better user experience
    ✅ Works with tools automatically
    ✅ Simple async for loop pattern
    ✅ Production-ready with error handling
    
    📝 NEXT STEPS:
    ✓ Run: python 05_streaming_responses.py
    ✓ Experiment: Compare run() vs run_stream()
    ✓ Next lesson: 06_structured_output.py
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

