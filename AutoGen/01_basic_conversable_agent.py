"""
================================================================================
01 - Basic ConversableAgent
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ What is a ConversableAgent?
✓ How to create your first agent
✓ How to configure LLM settings
✓ How to get responses from an agent

CONCEPTS COVERED:
----------------
- ConversableAgent class
- LLM configuration (config_list)
- System messages
- Basic agent properties

TIME: 10 minutes | DIFFICULTY: ⭐

================================================================================
"""

import os
from autogen import ConversableAgent


# ============================================================================
# CONCEPT 1: What is a ConversableAgent?
# ============================================================================
"""
ConversableAgent is the CORE BUILDING BLOCK in AutoGen.

Think of it like this:
- Semantic Kernel has: Kernel + Agents
- AutoGen has: ConversableAgent (one unified concept)

A ConversableAgent can:
✓ Talk to LLMs (like GPT-4)
✓ Talk to other agents
✓ Talk to humans
✓ Execute tools/functions
✓ Execute code

It's VERY flexible - you configure its behavior based on your needs.
"""


# ============================================================================
# CONCEPT 2: Creating Your First ConversableAgent
# ============================================================================

def example_1_basic_agent():
    """
    Create the simplest possible ConversableAgent.
    This agent can talk to an LLM and respond to messages.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Basic ConversableAgent")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # STEP 1: Configure the LLM
    # -----------------------------------------------------------------------
    # AutoGen uses a "config_list" - a list of LLM configurations.
    # Why a list? So it can fallback if one fails!
    
    config_list = [
        {
            "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ]
    
    # -----------------------------------------------------------------------
    # STEP 2: Create the Agent
    # -----------------------------------------------------------------------
    
    assistant = ConversableAgent(
        name="Assistant",                          # Give it a name (for logging)
        system_message="You are a helpful AI assistant.",  # Like the agent's "personality"
        llm_config={"config_list": config_list},  # Connect it to the LLM
    )
    
    print("✅ Created a basic ConversableAgent!")
    print(f"   Name: {assistant.name}")
    print(f"   System Message: {assistant.system_message}")
    
    # OBSERVATION:
    # This agent can now talk to GPT-4, but we haven't sent it a message yet!
    # We'll do that in later examples.


# ============================================================================
# CONCEPT 3: Understanding LLM Configuration
# ============================================================================

def example_2_llm_config():
    """
    Explore different LLM configuration options.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: LLM Configuration Options")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # BASIC CONFIG
    # -----------------------------------------------------------------------
    basic_config = [
        {
            "model": "gpt-4o-mini",
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ]
    
    # -----------------------------------------------------------------------
    # ADVANCED CONFIG (with more options)
    # -----------------------------------------------------------------------
    advanced_config = [
        {
            "model": "gpt-4o-mini",
            "api_key": os.getenv("OPENAI_API_KEY"),
            "temperature": 0.7,      # Controls randomness (0.0 = focused, 1.0 = creative)
            "max_tokens": 1000,      # Maximum response length
            "top_p": 0.9,           # Alternative to temperature
        }
    ]
    
    # -----------------------------------------------------------------------
    # FALLBACK CONFIG (multiple LLMs)
    # -----------------------------------------------------------------------
    # If the first model fails, AutoGen tries the second one!
    fallback_config = [
        {
            "model": "gpt-4o",
            "api_key": os.getenv("OPENAI_API_KEY"),
        },
        {
            "model": "gpt-4o-mini",  # Cheaper fallback
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ]
    
    # Create agents with different configs
    basic_agent = ConversableAgent(
        name="BasicAgent",
        llm_config={"config_list": basic_config}
    )
    
    advanced_agent = ConversableAgent(
        name="AdvancedAgent",
        llm_config={"config_list": advanced_config}
    )
    
    print("✅ Created agents with different LLM configurations!")
    print(f"   Basic Agent: {basic_agent.name}")
    print(f"   Advanced Agent: {advanced_agent.name}")
    
    # KEY INSIGHT:
    # The config_list gives you flexibility and reliability!


# ============================================================================
# CONCEPT 4: System Messages (Agent Personality)
# ============================================================================

def example_3_system_messages():
    """
    System messages define HOW the agent behaves.
    Think of it as the agent's "instructions" or "personality".
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: System Messages")
    print("="*70)
    
    config_list = [
        {
            "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ]
    
    # -----------------------------------------------------------------------
    # Different agents with different personalities
    # -----------------------------------------------------------------------
    
    # A helpful assistant
    helpful_agent = ConversableAgent(
        name="HelpfulAssistant",
        system_message="You are a helpful, friendly assistant.",
        llm_config={"config_list": config_list}
    )
    
    # A concise responder
    concise_agent = ConversableAgent(
        name="ConciseAssistant",
        system_message="You are a concise assistant. Answer in one sentence or less.",
        llm_config={"config_list": config_list}
    )
    
    # A creative writer
    creative_agent = ConversableAgent(
        name="CreativeWriter",
        system_message=(
            "You are a creative writer who loves poetry and metaphors. "
            "Make your responses artistic and engaging."
        ),
        llm_config={"config_list": config_list}
    )
    
    # A domain expert
    expert_agent = ConversableAgent(
        name="PythonExpert",
        system_message=(
            "You are a Python programming expert. "
            "Provide detailed, accurate technical answers about Python. "
            "Include code examples when helpful."
        ),
        llm_config={"config_list": config_list}
    )
    
    print("✅ Created agents with different system messages!")
    print(f"   1. {helpful_agent.name}: Friendly and helpful")
    print(f"   2. {concise_agent.name}: Brief and to the point")
    print(f"   3. {creative_agent.name}: Artistic and engaging")
    print(f"   4. {expert_agent.name}: Technical expert")
    
    # KEY INSIGHT:
    # System messages are POWERFUL! They define the agent's behavior.
    # Choose them carefully based on your use case.


# ============================================================================
# CONCEPT 5: Agent Without LLM (for special cases)
# ============================================================================

def example_4_no_llm():
    """
    You can create agents WITHOUT an LLM.
    Why? For agents that just execute actions or represent humans!
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Agent Without LLM")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # Set llm_config=False to create an agent without LLM
    # -----------------------------------------------------------------------
    
    no_llm_agent = ConversableAgent(
        name="NoLLMAgent",
        llm_config=False,  # ← No LLM!
    )
    
    print("✅ Created an agent without LLM!")
    print(f"   Name: {no_llm_agent.name}")
    print(f"   Has LLM: {no_llm_agent.llm_config is not False}")
    
    # USE CASES:
    # - User Proxy agents (execute tools, represent humans)
    # - Code execution agents
    # - Agents that just relay messages
    
    # We'll see this pattern more in 02_user_proxy_agent.py!


# ============================================================================
# CONCEPT 6: Comparing with Semantic Kernel
# ============================================================================

def example_5_comparison():
    """
    Compare AutoGen's ConversableAgent with Semantic Kernel's pattern.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: AutoGen vs Semantic Kernel")
    print("="*70)
    
    print("\n📊 PATTERN COMPARISON:")
    print("\n" + "-"*70)
    print("SEMANTIC KERNEL:")
    print("-"*70)
    print("""
    # 1. Create Kernel
    kernel = Kernel()
    
    # 2. Add AI Service
    kernel.add_service(AzureChatCompletion(...))
    
    # 3. Create Agent
    agent = ChatCompletionAgent(
        kernel=kernel,
        name="Assistant",
        instructions="You are helpful"
    )
    """)
    
    print("\n" + "-"*70)
    print("AUTOGEN:")
    print("-"*70)
    print("""
    # 1. Create Agent (everything in one!)
    agent = ConversableAgent(
        name="Assistant",
        system_message="You are helpful",
        llm_config={"config_list": [...]}
    )
    """)
    
    print("\n" + "-"*70)
    print("KEY DIFFERENCES:")
    print("-"*70)
    print("""
    Semantic Kernel:
    ✓ Separate Kernel + Agent concepts
    ✓ More structured, production-oriented
    ✓ Multiple specialized agent types
    
    AutoGen:
    ✓ Unified ConversableAgent concept
    ✓ More flexible, research-oriented
    ✓ One agent type, many configurations
    """)


# ============================================================================
# PUTTING IT ALL TOGETHER
# ============================================================================

def example_6_putting_it_together():
    """
    Create a well-configured agent ready for real use.
    """
    print("\n" + "="*70)
    print("EXAMPLE 6: Well-Configured Agent")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # Best practice configuration
    # -----------------------------------------------------------------------
    
    config_list = [
        {
            "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            "api_key": os.getenv("OPENAI_API_KEY"),
            "temperature": 0.7,
        }
    ]
    
    agent = ConversableAgent(
        name="ProductionAssistant",
        system_message=(
            "You are a helpful AI assistant. "
            "Provide accurate, helpful responses. "
            "If you're unsure about something, say so. "
            "Keep responses concise but complete."
        ),
        llm_config={"config_list": config_list},
    )
    
    print("✅ Created a production-ready agent!")
    print(f"   Name: {agent.name}")
    print(f"   Model: {config_list[0]['model']}")
    print(f"   Temperature: {config_list[0]['temperature']}")
    
    # This agent is ready to use in real applications!
    # In the next lessons, we'll learn how to actually talk to it.


# ============================================================================
# MAIN FUNCTION - Run all examples
# ============================================================================

def main():
    """
    Run all examples in sequence.
    """
    print("\n" + "="*70)
    print("01 - BASIC CONVERSABLE AGENT")
    print("Learning the foundation of AutoGen")
    print("="*70)
    
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("\n⚠️  WARNING: OPENAI_API_KEY not set!")
        print("Set it using: set OPENAI_API_KEY=your-key")
        print("Examples will show structure but won't call the API.\n")
    
    # Run all examples
    example_1_basic_agent()
    example_2_llm_config()
    example_3_system_messages()
    example_4_no_llm()
    example_5_comparison()
    example_6_putting_it_together()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ ConversableAgent is the core building block in AutoGen
    ✅ config_list configures the LLM connection
    ✅ system_message defines agent behavior/personality
    ✅ Agents can work with or without an LLM
    ✅ AutoGen is more unified than Semantic Kernel
    
    📝 NEXT STEPS:
    ✓ Run this file: python 01_basic_conversable_agent.py
    ✓ Experiment: Change system messages, try different configs
    ✓ Next lesson: 02_user_proxy_agent.py
    """)
    print("="*70 + "\n")


# ============================================================================
# RUN THE EXAMPLES
# ============================================================================

if __name__ == "__main__":
    main()

