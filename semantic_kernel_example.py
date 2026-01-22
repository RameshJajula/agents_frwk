"""
Semantic Kernel Agent Framework Examples
=========================================

This file demonstrates how to build agents using Microsoft's Semantic Kernel Agent Framework.
Based on official Microsoft documentation accessed via MCP.

Key Features:
- ChatCompletionAgent for basic agents
- Plugin integration for extended functionality
- Multi-agent orchestration
- Thread-based conversation management
"""

import asyncio
import os
from typing import Annotated

from semantic_kernel import Kernel
from semantic_kernel.agents import ChatCompletionAgent
from semantic_kernel.connectors.ai import FunctionChoiceBehavior
from semantic_kernel.connectors.ai.open_ai import (
    AzureChatCompletion,
    AzureChatPromptExecutionSettings,
)
from semantic_kernel.functions import kernel_function, KernelArguments


# ============================================================================
# Example 1: Basic ChatCompletionAgent
# ============================================================================
async def example_basic_agent():
    """
    Create a simple ChatCompletionAgent with direct service configuration.
    This is the simplest way to create an agent.
    """
    print("\n" + "="*60)
    print("Example 1: Basic ChatCompletionAgent")
    print("="*60)
    
    # Create the agent by directly providing the chat completion service
    agent = ChatCompletionAgent(
        service=AzureChatCompletion(
            deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        ),
        name="HelperAgent",
        instructions="You are a helpful assistant that provides clear and concise answers.",
    )
    
    print("✓ Basic agent created successfully")
    print(f"  Agent Name: {agent.name}")
    print(f"  Instructions: {agent.instructions}")


# ============================================================================
# Example 2: Agent with Kernel
# ============================================================================
async def example_agent_with_kernel():
    """
    Create an agent using a Kernel instance.
    This approach is useful when you need to share services across multiple agents.
    """
    print("\n" + "="*60)
    print("Example 2: Agent with Kernel")
    print("="*60)
    
    # Create the Kernel
    kernel = Kernel()
    
    # Add the chat completion service to the kernel
    kernel.add_service(AzureChatCompletion(
        deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
        endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    ))
    
    # Create the agent using the kernel
    agent = ChatCompletionAgent(
        kernel=kernel,
        name="KernelAgent",
        instructions="You are an AI assistant powered by Semantic Kernel.",
    )
    
    print("✓ Agent with Kernel created successfully")
    print(f"  Agent Name: {agent.name}")
    print(f"  Kernel Services: {len(kernel.services)}")


# ============================================================================
# Example 3: Agent with Plugins (Tools/Functions)
# ============================================================================
class WeatherPlugin:
    """Sample plugin that provides weather information."""
    
    @kernel_function(description="Get the current weather for a location")
    def get_weather(
        self,
        location: Annotated[str, "The city and state, e.g. San Francisco, CA"]
    ) -> Annotated[str, "The current weather"]:
        """Get weather for a location (mock implementation)."""
        # In a real implementation, this would call a weather API
        return f"The weather in {location} is sunny with a temperature of 72°F."
    
    @kernel_function(description="Get the weather forecast for the next 5 days")
    def get_forecast(
        self,
        location: Annotated[str, "The city and state, e.g. San Francisco, CA"]
    ) -> Annotated[str, "The 5-day forecast"]:
        """Get weather forecast (mock implementation)."""
        return f"5-day forecast for {location}: Sunny, Cloudy, Rainy, Sunny, Partly Cloudy"


async def example_agent_with_plugins():
    """
    Create an agent with plugins (tools/functions).
    This demonstrates how agents can interact with external services.
    """
    print("\n" + "="*60)
    print("Example 3: Agent with Plugins")
    print("="*60)
    
    # Create the Kernel
    kernel = Kernel()
    
    # Add the chat completion service
    kernel.add_service(AzureChatCompletion(
        deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
        endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    ))
    
    # Configure function choice behavior for automatic function calling
    settings = AzureChatPromptExecutionSettings()
    settings.function_choice_behavior = FunctionChoiceBehavior.Auto()
    
    # Add the plugin to the kernel
    kernel.add_plugin(WeatherPlugin(), plugin_name="WeatherPlugin")
    
    # Create the agent with plugins
    agent = ChatCompletionAgent(
        kernel=kernel,
        name="WeatherAgent",
        instructions="You are a weather assistant. Use the available weather functions to help users.",
        arguments=KernelArguments(settings=settings),
    )
    
    print("✓ Agent with Plugins created successfully")
    print(f"  Agent Name: {agent.name}")
    print(f"  Available Plugins: {list(kernel.plugins.keys())}")
    print(f"  Functions: {[f.name for f in kernel.plugins['WeatherPlugin']]}")


# ============================================================================
# Example 4: Agent with Direct Plugin Configuration
# ============================================================================
async def example_agent_direct_plugins():
    """
    Create an agent with plugins specified directly in the constructor.
    This is a more concise approach for simple scenarios.
    """
    print("\n" + "="*60)
    print("Example 4: Agent with Direct Plugin Configuration")
    print("="*60)
    
    # Create the agent with plugins directly
    agent = ChatCompletionAgent(
        service=AzureChatCompletion(
            deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        ),
        name="DirectPluginAgent",
        instructions="You are a helpful weather assistant.",
        plugins=[WeatherPlugin()],
    )
    
    print("✓ Agent with Direct Plugins created successfully")
    print(f"  Agent Name: {agent.name}")


# ============================================================================
# Example 5: Agent with Templated Instructions
# ============================================================================
async def example_agent_with_templates():
    """
    Create an agent with templated instructions.
    This allows dynamic instruction customization.
    """
    print("\n" + "="*60)
    print("Example 5: Agent with Templated Instructions")
    print("="*60)
    
    agent = ChatCompletionAgent(
        service=AzureChatCompletion(
            deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        ),
        name="StoryTeller",
        instructions="Tell a story about {{$topic}} that is {{$length}} sentences long.",
        arguments=KernelArguments(topic="a brave knight", length="3"),
    )
    
    print("✓ Agent with Templated Instructions created successfully")
    print(f"  Agent Name: {agent.name}")
    print(f"  Template Variables: topic={{$topic}}, length={{$length}}")


# ============================================================================
# Example 6: Multi-Agent Collaboration (Reviewer + Writer)
# ============================================================================
async def example_multi_agent_collaboration():
    """
    Create multiple agents that collaborate on a task.
    This demonstrates the power of multi-agent systems.
    """
    print("\n" + "="*60)
    print("Example 6: Multi-Agent Collaboration")
    print("="*60)
    
    # Create a shared kernel
    kernel = Kernel()
    kernel.add_service(AzureChatCompletion(
        deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
        endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    ))
    
    # Create a Reviewer agent
    reviewer_agent = ChatCompletionAgent(
        kernel=kernel,
        name="Reviewer",
        instructions="""
        Your responsibility is to review and identify how to improve user provided content.
        If the user has provided input or direction for content already provided, specify how to address this input.
        Never directly perform the correction or provide an example.
        Once the content has been updated in a subsequent response, review it again until it is satisfactory.
        
        RULES:
        - Only identify suggestions that are specific and actionable.
        - Verify previous suggestions have been addressed.
        - Never repeat previous suggestions.
        """,
    )
    
    # Create a Writer agent
    writer_agent = ChatCompletionAgent(
        kernel=kernel,
        name="Writer",
        instructions="""
        Your sole responsibility is to rewrite content according to review suggestions.
        - Always apply all review directions.
        - Always revise the content in its entirety without explanation.
        - Never address the user.
        """,
    )
    
    print("✓ Multi-Agent Collaboration setup created successfully")
    print(f"  Agent 1: {reviewer_agent.name}")
    print(f"  Agent 2: {writer_agent.name}")
    print("  Collaboration Pattern: Reviewer → Writer → Reviewer (iterative)")


# ============================================================================
# Example 7: Agent Types in Semantic Kernel
# ============================================================================
async def example_agent_types():
    """
    Overview of different agent types available in Semantic Kernel.
    """
    print("\n" + "="*60)
    print("Example 7: Agent Types in Semantic Kernel")
    print("="*60)
    
    agent_types = {
        "ChatCompletionAgent": "Basic agent using chat completion models",
        "OpenAIAssistantAgent": "Agent using OpenAI's Assistant API",
        "AzureAIAgent": "Agent using Azure AI services",
        "OpenAIResponsesAgent": "Agent using OpenAI's Responses API",
        "CopilotStudioAgent": "Agent integrated with Microsoft Copilot Studio",
    }
    
    print("Available Agent Types:")
    for agent_type, description in agent_types.items():
        print(f"  • {agent_type}: {description}")


# ============================================================================
# Example 8: Orchestration Patterns
# ============================================================================
async def example_orchestration_patterns():
    """
    Overview of orchestration patterns for multi-agent systems.
    """
    print("\n" + "="*60)
    print("Example 8: Orchestration Patterns")
    print("="*60)
    
    patterns = {
        "Concurrent": "Broadcasts a task to all agents, collects results independently",
        "Sequential": "Passes the result from one agent to the next in a defined order",
        "Handoff": "Dynamically passes control between agents based on context or rules",
        "Group Chat": "Agents communicate in a shared conversation space",
        "Magentic": "Manager coordinates specialized agents (inspired by AutoGen's Magentic-One)",
    }
    
    print("Available Orchestration Patterns:")
    for pattern, description in patterns.items():
        print(f"  • {pattern}: {description}")


# ============================================================================
# Main Function
# ============================================================================
async def main():
    """Run all examples."""
    print("\n" + "="*60)
    print("SEMANTIC KERNEL AGENT FRAMEWORK EXAMPLES")
    print("Based on Microsoft Documentation via MCP")
    print("="*60)
    
    # Check for required environment variables
    required_vars = ["AZURE_OPENAI_ENDPOINT", "AZURE_OPENAI_API_KEY"]
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        print("\n⚠️  WARNING: The following environment variables are not set:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\n   These examples will show the structure but won't execute API calls.")
        print("   Set these variables to run the full examples.\n")
    
    # Run all examples
    await example_basic_agent()
    await example_agent_with_kernel()
    await example_agent_with_plugins()
    await example_agent_direct_plugins()
    await example_agent_with_templates()
    await example_multi_agent_collaboration()
    await example_agent_types()
    await example_orchestration_patterns()
    
    print("\n" + "="*60)
    print("✓ All examples completed successfully!")
    print("="*60 + "\n")


if __name__ == "__main__":
    asyncio.run(main())


