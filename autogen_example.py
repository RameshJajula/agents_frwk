"""
AutoGen Agent Framework Examples
=================================

This file demonstrates how to build agents using Microsoft's AutoGen framework.
Based on official Microsoft documentation accessed via MCP.

Key Features:
- ConversableAgent for flexible agent creation
- Tool registration and execution
- Multi-agent conversations
- Human-in-the-loop support
"""

import os
from typing import Annotated, Literal

from autogen import ConversableAgent


# ============================================================================
# Example 1: Basic ConversableAgent
# ============================================================================
def example_basic_agent():
    """
    Create a basic ConversableAgent.
    This is the fundamental building block in AutoGen.
    """
    print("\n" + "="*60)
    print("Example 1: Basic ConversableAgent")
    print("="*60)
    
    # Configuration for the LLM
    config_list = [
        {
            "model": os.getenv("OPENAI_MODEL", "gpt-4"),
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ]
    
    # Create a basic assistant agent
    assistant = ConversableAgent(
        name="Assistant",
        system_message="You are a helpful AI assistant.",
        llm_config={"config_list": config_list},
    )
    
    print("✓ Basic ConversableAgent created successfully")
    print(f"  Agent Name: {assistant.name}")
    print(f"  System Message: {assistant.system_message}")


# ============================================================================
# Example 2: User Proxy Agent
# ============================================================================
def example_user_proxy_agent():
    """
    Create a User Proxy Agent that can execute code and tools.
    This agent acts as a proxy for the user and can execute actions.
    """
    print("\n" + "="*60)
    print("Example 2: User Proxy Agent")
    print("="*60)
    
    # Create a user proxy agent that can execute code
    user_proxy = ConversableAgent(
        name="UserProxy",
        llm_config=False,  # No LLM for user proxy
        human_input_mode="NEVER",  # No human input required
        code_execution_config={"use_docker": False},  # Execute code locally
    )
    
    print("✓ User Proxy Agent created successfully")
    print(f"  Agent Name: {user_proxy.name}")
    print(f"  Human Input Mode: NEVER")
    print(f"  Code Execution: Enabled")


# ============================================================================
# Example 3: Agent with Tool Registration
# ============================================================================
def example_agent_with_tools():
    """
    Create agents with tool (function) registration.
    This demonstrates AutoGen's approach to function calling.
    """
    print("\n" + "="*60)
    print("Example 3: Agent with Tool Registration")
    print("="*60)
    
    # Define a calculator tool
    Operator = Literal["+", "-", "*", "/"]
    
    def calculator(a: int, b: int, operator: Annotated[Operator, "operator"]) -> int:
        """Perform basic arithmetic operations."""
        if operator == "+":
            return a + b
        elif operator == "-":
            return a - b
        elif operator == "*":
            return a * b
        elif operator == "/":
            return int(a / b)
        else:
            raise ValueError("Invalid operator")
    
    # Configuration for the LLM
    config_list = [
        {
            "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ]
    
    # Create the assistant agent that suggests tool calls
    assistant = ConversableAgent(
        name="Assistant",
        system_message=(
            "You are a helpful AI assistant. "
            "You can help with simple calculations. "
            "Return 'TERMINATE' when the task is done."
        ),
        llm_config={"config_list": config_list},
    )
    
    # Create the user proxy agent that executes tool calls
    user_proxy = ConversableAgent(
        name="ToolAgent",
        llm_config=False,
        is_termination_msg=lambda msg: msg.get("content") is not None and "TERMINATE" in msg["content"],
        human_input_mode="NEVER",
    )
    
    # Register the tool with both agents
    # The assistant can suggest using the tool
    assistant.register_for_llm(name="calculator", description="A simple calculator")(calculator)
    # The user proxy can execute the tool
    user_proxy.register_for_execution(name="calculator")(calculator)
    
    print("✓ Agents with Tool Registration created successfully")
    print(f"  Assistant Agent: {assistant.name}")
    print(f"  Tool Agent: {user_proxy.name}")
    print(f"  Registered Tool: calculator")


# ============================================================================
# Example 4: Multi-Agent Conversation
# ============================================================================
def example_multi_agent_conversation():
    """
    Create a multi-agent conversation setup.
    This demonstrates how agents communicate with each other.
    """
    print("\n" + "="*60)
    print("Example 4: Multi-Agent Conversation")
    print("="*60)
    
    # Configuration for the LLM
    config_list = [
        {
            "model": os.getenv("OPENAI_MODEL", "gpt-4"),
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ]
    
    # Create a research agent
    researcher = ConversableAgent(
        name="Researcher",
        system_message=(
            "You are a research assistant. "
            "Your job is to gather information and provide insights. "
            "When you're done, say 'RESEARCH COMPLETE'."
        ),
        llm_config={"config_list": config_list},
    )
    
    # Create a writer agent
    writer = ConversableAgent(
        name="Writer",
        system_message=(
            "You are a content writer. "
            "Your job is to write engaging content based on research. "
            "When you're done, say 'TERMINATE'."
        ),
        llm_config={"config_list": config_list},
    )
    
    # Create a user proxy to manage the conversation
    user_proxy = ConversableAgent(
        name="UserProxy",
        llm_config=False,
        is_termination_msg=lambda msg: msg.get("content") is not None and "TERMINATE" in msg["content"],
        human_input_mode="NEVER",
    )
    
    print("✓ Multi-Agent Conversation setup created successfully")
    print(f"  Agent 1: {researcher.name} (Researcher)")
    print(f"  Agent 2: {writer.name} (Writer)")
    print(f"  Agent 3: {user_proxy.name} (Coordinator)")


# ============================================================================
# Example 5: Human-in-the-Loop Agent
# ============================================================================
def example_human_in_the_loop():
    """
    Create an agent with human-in-the-loop support.
    This allows human intervention in the agent workflow.
    """
    print("\n" + "="*60)
    print("Example 5: Human-in-the-Loop Agent")
    print("="*60)
    
    # Configuration for the LLM
    config_list = [
        {
            "model": os.getenv("OPENAI_MODEL", "gpt-4"),
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ]
    
    # Create an agent that asks for human input
    assistant = ConversableAgent(
        name="Assistant",
        system_message="You are a helpful assistant that may need human guidance.",
        llm_config={"config_list": config_list},
    )
    
    # Create a user proxy with human input
    user_proxy = ConversableAgent(
        name="UserProxy",
        llm_config=False,
        human_input_mode="ALWAYS",  # Always ask for human input
        code_execution_config=False,
    )
    
    print("✓ Human-in-the-Loop setup created successfully")
    print(f"  Assistant: {assistant.name}")
    print(f"  User Proxy: {user_proxy.name}")
    print(f"  Human Input Mode: ALWAYS")


# ============================================================================
# Example 6: AutoGen Conversation Patterns
# ============================================================================
def example_conversation_patterns():
    """
    Overview of AutoGen conversation patterns.
    """
    print("\n" + "="*60)
    print("Example 6: AutoGen Conversation Patterns")
    print("="*60)
    
    patterns = {
        "Two-Agent Chat": "assistant.initiate_chat(user_proxy, message='...')",
        "Group Chat": "GroupChat with multiple agents and a manager",
        "Sequential Chat": "Agents take turns in a predefined sequence",
        "Nested Chat": "Agents can spawn sub-conversations",
        "Human-in-the-Loop": "Human input at various stages",
    }
    
    print("Common Conversation Patterns:")
    for pattern, description in patterns.items():
        print(f"  • {pattern}: {description}")


# ============================================================================
# Example 7: AutoGen vs Semantic Kernel
# ============================================================================
def example_autogen_vs_semantic_kernel():
    """
    Highlight key differences between AutoGen and Semantic Kernel.
    """
    print("\n" + "="*60)
    print("Example 7: AutoGen vs Semantic Kernel")
    print("="*60)
    
    print("\nAutoGen Characteristics:")
    print("  • Research-oriented, experimental")
    print("  • Flexible agent communication patterns")
    print("  • ConversableAgent as core abstraction")
    print("  • register_for_llm() / register_for_execution() pattern")
    print("  • Rapid prototyping and experimentation")
    print("  • May have breaking changes")
    
    print("\nSemantic Kernel Characteristics:")
    print("  • Production-ready, stable APIs")
    print("  • Multiple specialized agent types")
    print("  • Built on Kernel with Plugins and Functions")
    print("  • Pre-built orchestration patterns")
    print("  • Enterprise support and SLAs")
    print("  • Non-breaking changes")
    
    print("\nEvolution Path:")
    print("  AutoGen (Research) → Semantic Kernel (Production)")
    print("  Features proven in AutoGen move to Semantic Kernel")


# ============================================================================
# Example 8: Magentic-One Pattern
# ============================================================================
def example_magentic_one():
    """
    Overview of the Magentic-One pattern invented by AutoGen.
    This pattern has been adopted by Semantic Kernel.
    """
    print("\n" + "="*60)
    print("Example 8: Magentic-One Pattern")
    print("="*60)
    
    print("\nMagentic-One System:")
    print("  • Invented by AutoGen (Microsoft Research)")
    print("  • Multi-agent system for complex tasks")
    print("  • Manager agent coordinates specialized agents")
    print("  • Dynamic agent selection based on context")
    print("  • Shared context and progress tracking")
    
    print("\nSpecialized Agents in Magentic-One:")
    print("  • WebSurfer: Web browsing and research")
    print("  • FileSurfer: File system operations")
    print("  • Coder: Code generation and execution")
    print("  • ComputerTerminal: Command execution")
    
    print("\nAdoption:")
    print("  • Now available in Semantic Kernel as 'Magentic' orchestration")
    print("  • Example of AutoGen → Semantic Kernel evolution")


# ============================================================================
# Main Function
# ============================================================================
def main():
    """Run all examples."""
    print("\n" + "="*60)
    print("AUTOGEN AGENT FRAMEWORK EXAMPLES")
    print("Based on Microsoft Documentation via MCP")
    print("="*60)
    
    # Check for required environment variables
    if not os.getenv("OPENAI_API_KEY"):
        print("\n⚠️  WARNING: OPENAI_API_KEY environment variable is not set.")
        print("   These examples will show the structure but won't execute API calls.")
        print("   Set this variable to run the full examples.\n")
    
    # Run all examples
    example_basic_agent()
    example_user_proxy_agent()
    example_agent_with_tools()
    example_multi_agent_conversation()
    example_human_in_the_loop()
    example_conversation_patterns()
    example_autogen_vs_semantic_kernel()
    example_magentic_one()
    
    print("\n" + "="*60)
    print("✓ All examples completed successfully!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()


