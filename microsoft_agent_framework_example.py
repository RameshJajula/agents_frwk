"""
Microsoft Agent Framework Examples (NEW)
=========================================

This demonstrates the NEW Microsoft Agent Framework recently introduced in Azure.
This is the simplest and most modern way to build agents in Azure.

Based on official Microsoft documentation accessed via MCP.

Key Features:
- Unified AIAgent abstraction
- Simple, modern API
- Native Azure AI Foundry support
- Built-in streaming
- Easy multi-turn conversations
"""

import asyncio
import os
from typing import Annotated

from azure.identity.aio import AzureCliCredential


# ============================================================================
# Example 1: Basic Agent (Simplest approach)
# ============================================================================
async def example_basic_agent():
    """
    Create the simplest possible agent with Microsoft Agent Framework.
    This is the recommended starting point.
    """
    print("\n" + "="*60)
    print("Example 1: Basic Agent with Microsoft Agent Framework")
    print("="*60)
    
    try:
        from agent_framework import ChatAgent
        from agent_framework.azure import AzureAIAgentClient
        
        async with (
            AzureCliCredential() as credential,
            ChatAgent(
                chat_client=AzureAIAgentClient(async_credential=credential),
                instructions="You are a helpful assistant that provides clear answers.",
                name="HelperAgent"
            ) as agent
        ):
            print("✓ Agent created successfully")
            print(f"  Agent Name: HelperAgent")
            print(f"  Backend: Azure AI Foundry")
            
    except ImportError:
        print("⚠ Install: pip install agent-framework agent-framework[azure-ai]")


# ============================================================================
# Example 2: Agent with Explicit Configuration
# ============================================================================
async def example_explicit_config():
    """
    Create an agent with explicit configuration instead of environment variables.
    """
    print("\n" + "="*60)
    print("Example 2: Agent with Explicit Configuration")
    print("="*60)
    
    try:
        from agent_framework.azure import AzureAIAgentClient
        from agent_framework import ChatAgent
        
        async with (
            AzureCliCredential() as credential,
            ChatAgent(
                chat_client=AzureAIAgentClient(
                    async_credential=credential,
                    project_endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
                    model_deployment_name=os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME", "gpt-4o-mini")
                ),
                instructions="You are a helpful coding assistant.",
                name="CodingHelper"
            ) as agent
        ):
            print("✓ Agent with explicit config created")
            print(f"  Project: {os.getenv('AZURE_AI_PROJECT_ENDPOINT', 'Not set')}")
            
    except ImportError:
        print("⚠ Install: pip install agent-framework agent-framework[azure-ai]")


# ============================================================================
# Example 3: Single-Turn Conversation
# ============================================================================
async def example_single_turn():
    """
    Demonstrate a simple single-turn conversation.
    """
    print("\n" + "="*60)
    print("Example 3: Single-Turn Conversation")
    print("="*60)
    
    try:
        from agent_framework import ChatAgent
        from agent_framework.azure import AzureAIAgentClient
        
        async with (
            AzureCliCredential() as credential,
            ChatAgent(
                chat_client=AzureAIAgentClient(async_credential=credential),
                instructions="You are a helpful assistant.",
                name="Assistant"
            ) as agent
        ):
            # Single interaction - no thread needed
            response = await agent.run("What is 2+2?")
            print(f"✓ Response: {response.text}")
            
    except ImportError:
        print("⚠ Install: pip install agent-framework agent-framework[azure-ai]")


# ============================================================================
# Example 4: Multi-Turn Conversation with Thread
# ============================================================================
async def example_multi_turn():
    """
    Demonstrate multi-turn conversation with persistent thread.
    """
    print("\n" + "="*60)
    print("Example 4: Multi-Turn Conversation")
    print("="*60)
    
    try:
        from agent_framework import ChatAgent
        from agent_framework.azure import AzureAIAgentClient
        
        async with (
            AzureCliCredential() as credential,
            ChatAgent(
                chat_client=AzureAIAgentClient(async_credential=credential),
                instructions="You are a helpful assistant.",
                name="Assistant"
            ) as agent
        ):
            # Create a thread for conversation state
            thread = agent.get_new_thread()
            
            # First turn
            response1 = await agent.run("My name is Alice", thread=thread)
            print(f"  Turn 1: {response1.text[:50]}...")
            
            # Second turn - agent remembers context
            response2 = await agent.run("What's my name?", thread=thread)
            print(f"✓ Turn 2: {response2.text}")
            
    except ImportError:
        print("⚠ Install: pip install agent-framework agent-framework[azure-ai]")


# ============================================================================
# Example 5: Streaming Responses
# ============================================================================
async def example_streaming():
    """
    Get streaming responses as they are generated.
    """
    print("\n" + "="*60)
    print("Example 5: Streaming Responses")
    print("="*60)
    
    try:
        from agent_framework import ChatAgent
        from agent_framework.azure import AzureAIAgentClient
        
        async with (
            AzureCliCredential() as credential,
            ChatAgent(
                chat_client=AzureAIAgentClient(async_credential=credential),
                instructions="You are a helpful assistant.",
                name="StreamingAgent"
            ) as agent
        ):
            print("  Streaming response: ", end="", flush=True)
            async for chunk in agent.run_stream("Tell me a short joke"):
                if chunk.text:
                    print(chunk.text, end="", flush=True)
            print("\n✓ Streaming complete")
            
    except ImportError:
        print("⚠ Install: pip install agent-framework agent-framework[azure-ai]")


# ============================================================================
# Example 6: Agent with Function Tools
# ============================================================================
async def example_with_tools():
    """
    Create an agent with custom function tools.
    """
    print("\n" + "="*60)
    print("Example 6: Agent with Function Tools")
    print("="*60)
    
    try:
        from agent_framework import ChatAgent
        from agent_framework.azure import AzureAIAgentClient
        
        # Define tool functions
        async def get_weather(location: Annotated[str, "City name"]) -> str:
            """Get the current weather for a location."""
            return f"Weather in {location}: Sunny, 72°F"
        
        async def get_forecast(location: Annotated[str, "City name"]) -> str:
            """Get 5-day forecast for a location."""
            return f"Forecast for {location}: Sunny, Cloudy, Rainy, Sunny, Cloudy"
        
        async with (
            AzureCliCredential() as credential,
            ChatAgent(
                chat_client=AzureAIAgentClient(async_credential=credential),
                instructions="You are a weather assistant. Use the available functions.",
                name="WeatherBot",
                functions=[get_weather, get_forecast]
            ) as agent
        ):
            print("✓ Agent with tools created")
            print("  Tools: get_weather, get_forecast")
            
    except ImportError:
        print("⚠ Install: pip install agent-framework agent-framework[azure-ai]")


# ============================================================================
# Example 7: Using Different Agent Types
# ============================================================================
async def example_agent_types():
    """
    Overview of different agent types in Microsoft Agent Framework.
    """
    print("\n" + "="*60)
    print("Example 7: Agent Types in Microsoft Agent Framework")
    print("="*60)
    
    agent_types = {
        "Azure AI Foundry Agent": "Uses Azure AI Agent Service (recommended)",
        "Azure OpenAI Chat Completion": "Uses Azure OpenAI Chat Completion",
        "Azure OpenAI Responses": "Uses Azure OpenAI Responses API",
        "OpenAI Chat Completion": "Uses OpenAI Chat Completion",
        "OpenAI Responses": "Uses OpenAI Responses API",
        "OpenAI Assistants": "Uses OpenAI Assistants API",
        "Any ChatClient": "Extensible to any chat client",
    }
    
    print("Available Agent Types:")
    for agent_type, description in agent_types.items():
        print(f"  • {agent_type}: {description}")


# ============================================================================
# Example 8: Persisting and Resuming Conversations
# ============================================================================
async def example_persist_conversation():
    """
    Demonstrate persisting and resuming conversations.
    """
    print("\n" + "="*60)
    print("Example 8: Persisting and Resuming Conversations")
    print("="*60)
    
    try:
        from agent_framework import ChatAgent
        from agent_framework.azure import AzureAIAgentClient
        
        async with (
            AzureCliCredential() as credential,
            ChatAgent(
                chat_client=AzureAIAgentClient(async_credential=credential),
                instructions="You are a helpful assistant.",
                name="PersistentAgent"
            ) as agent
        ):
            # Create a conversation
            thread = agent.get_new_thread()
            await agent.run("Remember this number: 42", thread=thread)
            
            # Serialize thread for storage
            serialized = await thread.serialize()
            print("✓ Thread serialized for storage")
            
            # Later, deserialize and continue
            resumed_thread = await agent.deserialize_thread(serialized)
            response = await agent.run("What number did I tell you?", thread=resumed_thread)
            print(f"✓ Resumed conversation: {response.text}")
            
    except ImportError:
        print("⚠ Install: pip install agent-framework agent-framework[azure-ai]")


# ============================================================================
# Example 9: Comparison with Other Frameworks
# ============================================================================
def example_framework_comparison():
    """
    Show how Microsoft Agent Framework compares to others.
    """
    print("\n" + "="*60)
    print("Example 9: Framework Comparison")
    print("="*60)
    
    print("\nMicrosoft Agent Framework (NEW):")
    print("  ✓ Simplest API - minimal boilerplate")
    print("  ✓ Unified AIAgent abstraction")
    print("  ✓ Native Azure AI Foundry support")
    print("  ✓ Modern async/await design")
    print("  ✓ Built-in streaming")
    print("  ✓ Easy thread management")
    
    print("\nVs Semantic Kernel:")
    print("  • Agent Framework: Simpler, unified")
    print("  • Semantic Kernel: More features, plugin ecosystem")
    print("  • Agent Framework: Best for new projects")
    print("  • Semantic Kernel: Best for complex orchestration")
    
    print("\nVs AutoGen:")
    print("  • Agent Framework: Production-ready")
    print("  • AutoGen: Research-oriented")
    print("  • Agent Framework: Simple API")
    print("  • AutoGen: Maximum flexibility")


# ============================================================================
# Example 10: Key Advantages
# ============================================================================
def example_key_advantages():
    """
    Highlight key advantages of Microsoft Agent Framework.
    """
    print("\n" + "="*60)
    print("Example 10: Why Choose Microsoft Agent Framework?")
    print("="*60)
    
    advantages = {
        "Simplicity": "Least amount of code, fastest to learn",
        "Modern": "Latest Microsoft recommendations (2024)",
        "Unified": "Single AIAgent works across all backends",
        "Native Azure": "Built for Azure AI Foundry",
        "Streaming": "Built-in streaming support",
        "Async": "Modern async/await patterns",
        "Flexible": "Supports multiple agent types",
        "Production-Ready": "Stable, supported, documented",
    }
    
    print("Key Advantages:")
    for advantage, description in advantages.items():
        print(f"  ✓ {advantage}: {description}")
    
    print("\n📌 Best Choice For:")
    print("  • New projects in Azure")
    print("  • Developers who want simplicity")
    print("  • Teams following Microsoft's latest guidance")
    print("  • Quick prototyping and MVPs")


# ============================================================================
# Main Function
# ============================================================================
async def main():
    """Run all examples."""
    print("\n" + "="*60)
    print("MICROSOFT AGENT FRAMEWORK EXAMPLES (NEW)")
    print("The Simplest Way to Build Agents in Azure")
    print("Based on Microsoft Documentation via MCP")
    print("="*60)
    
    # Check for required environment variables
    required_vars = ["AZURE_AI_PROJECT_ENDPOINT"]
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        print("\n⚠️  Note: Set these environment variables to run live examples:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\n   Examples will show structure only.\n")
    
    # Run all examples
    await example_basic_agent()
    await example_explicit_config()
    await example_single_turn()
    await example_multi_turn()
    await example_streaming()
    await example_with_tools()
    await example_agent_types()
    await example_persist_conversation()
    example_framework_comparison()
    example_key_advantages()
    
    print("\n" + "="*60)
    print("✓ All examples completed!")
    print("\n🎯 Quick Start: Use Microsoft Agent Framework for new projects")
    print("   It's the simplest and most modern approach!")
    print("="*60 + "\n")


if __name__ == "__main__":
    asyncio.run(main())


