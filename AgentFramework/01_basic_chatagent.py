"""
================================================================================
01 - Basic ChatAgent
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ What is a ChatAgent?
✓ How to create your first agent
✓ Chat clients (Azure OpenAI vs Azure AI)
✓ Simple agent configuration

CONCEPTS COVERED:
----------------
- ChatAgent class
- Chat clients (AzureOpenAIChatClient, AzureAIAgentClient)
- Agent instructions
- Basic authentication

TIME: 10 minutes | DIFFICULTY: ⭐

================================================================================
"""

import asyncio
import os
from azure.identity.aio import AzureCliCredential


# ============================================================================
# CONCEPT 1: What is a ChatAgent?
# ============================================================================
"""
ChatAgent = The SIMPLEST way to create an AI agent!

Think of it like this:
- Semantic Kernel: Kernel + Plugins + Agent (3 concepts)
- AutoGen: ConversableAgent + UserProxy (2 concepts)
- Agent Framework: ChatAgent (1 concept!) ← SIMPLEST!

A ChatAgent can:
✓ Talk to LLMs (like GPT-4)
✓ Use tools/functions
✓ Remember conversation history
✓ Stream responses in real-time
✓ Return structured JSON output

It's the MODERN, SIMPLE approach to AI agents.
"""


# ============================================================================
# CONCEPT 2: Two Ways to Create ChatAgent
# ============================================================================
"""
Agent Framework supports TWO Azure services:

1. Azure OpenAI (Direct OpenAI service)
   - You have Azure OpenAI resource
   - Direct access to GPT models
   - Chat completion endpoint

2. Azure AI (Azure AI Foundry/Projects)
   - You have Azure AI project
   - Agent service with advanced features
   - Managed agents

Both work great! Choose based on what you have set up.
"""


# ============================================================================
# EXAMPLE 1: ChatAgent with Azure OpenAI
# ============================================================================

async def example_1_azure_openai():
    """
    Create a ChatAgent using Azure OpenAI.
    This is the most common approach.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: ChatAgent with Azure OpenAI")
    print("="*70)
    
    # Check for required environment variables
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("⚠️  Skipping (environment variables not set)")
        print("\nTo run this example, set:")
        print("  set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/")
        print("  set AZURE_OPENAI_API_KEY=your-api-key")
        print("  set AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o-mini")
        return
    
    # -----------------------------------------------------------------------
    # Import the Azure OpenAI chat client
    # -----------------------------------------------------------------------
    from agent_framework.azure import AzureOpenAIChatClient
    
    # -----------------------------------------------------------------------
    # STEP 1: Create a chat client
    # -----------------------------------------------------------------------
    # The chat client connects to Azure OpenAI
    
    async with AzureCliCredential() as credential:
        chat_client = AzureOpenAIChatClient(
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            credential=credential,  # Using Azure CLI authentication
            ai_model_id=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini")
        )
        
        print("✅ Created AzureOpenAIChatClient")
        print(f"   Endpoint: {os.getenv('AZURE_OPENAI_ENDPOINT')}")
        print(f"   Model: {os.getenv('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o-mini')}")
        
        # -----------------------------------------------------------------------
        # STEP 2: Create an agent using the chat client
        # -----------------------------------------------------------------------
        
        agent = chat_client.create_agent(
            name="MyFirstAgent",
            instructions="You are a helpful AI assistant. Be friendly and concise."
        )
        
        print(f"✅ Created ChatAgent: {agent.name if hasattr(agent, 'name') else 'ChatAgent'}")
        
        # OBSERVATION:
        # That's it! Just 2 simple steps:
        # 1. Create chat client
        # 2. Create agent
        #
        # Compare to Semantic Kernel:
        #   - Create Kernel
        #   - Add service
        #   - Add plugins
        #   - Create agent
        #
        # Agent Framework is MUCH simpler! 🎉


# ============================================================================
# EXAMPLE 2: ChatAgent with Azure AI
# ============================================================================

async def example_2_azure_ai():
    """
    Create a ChatAgent using Azure AI (AI Foundry/Projects).
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: ChatAgent with Azure AI")
    print("="*70)
    
    # Check for required environment variables
    if not os.getenv("AZURE_AI_PROJECT_ENDPOINT"):
        print("⚠️  Skipping (environment variables not set)")
        print("\nTo run this example, set:")
        print("  set AZURE_AI_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project")
        print("  set AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-4o-mini")
        return
    
    # -----------------------------------------------------------------------
    # Import the Azure AI chat client
    # -----------------------------------------------------------------------
    from agent_framework.azure import AzureAIAgentClient
    
    # -----------------------------------------------------------------------
    # Create agent with Azure AI
    # -----------------------------------------------------------------------
    
    async with AzureCliCredential() as credential:
        chat_client = AzureAIAgentClient(
            async_credential=credential
        )
        
        agent = chat_client.create_agent(
            name="AzureAIAgent",
            instructions="You are a helpful assistant powered by Azure AI."
        )
        
        print("✅ Created ChatAgent with Azure AI")
        print("   Using Azure AI Foundry service")
        
        # DIFFERENCE:
        # Azure AI has more advanced features like:
        # - Built-in code interpreter
        # - File search
        # - Managed agent persistence


# ============================================================================
# EXAMPLE 3: Understanding Agent Instructions
# ============================================================================

async def example_3_instructions():
    """
    Instructions define the agent's behavior and personality.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Agent Instructions")
    print("="*70)
    
    print("\n📋 INSTRUCTIONS = AGENT'S PERSONALITY")
    print("\nExamples of different instructions:")
    
    # -----------------------------------------------------------------------
    # Different instruction styles
    # -----------------------------------------------------------------------
    
    instructions_examples = {
        "Generic Helper": "You are a helpful assistant.",
        
        "Technical Expert": (
            "You are a Python programming expert. "
            "Provide accurate, detailed technical answers. "
            "Include code examples when helpful."
        ),
        
        "Concise Responder": (
            "You are a concise assistant. "
            "Answer in one sentence or less unless asked for more detail."
        ),
        
        "Friendly Chat": (
            "You are a friendly, conversational assistant. "
            "Use a warm tone and engage naturally with users."
        ),
        
        "Domain Specific": (
            "You are a customer service agent for an e-commerce company. "
            "Help customers with orders, returns, and product questions. "
            "Be professional and empathetic."
        ),
    }
    
    for name, instruction in instructions_examples.items():
        print(f"\n{name}:")
        print(f'   "{instruction}"')
    
    print("\n💡 KEY INSIGHT:")
    print("   Instructions are like the agent's 'job description'")
    print("   Choose them carefully based on your use case!")


# ============================================================================
# EXAMPLE 4: Comparing with Other Frameworks
# ============================================================================

async def example_4_comparison():
    """
    Compare ChatAgent creation across frameworks.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Framework Comparison")
    print("="*70)
    
    print("\n📊 CREATING AN AGENT:")
    print("\n" + "-"*70)
    print("SEMANTIC KERNEL (Most complex):")
    print("-"*70)
    print("""
    from semantic_kernel import Kernel
    from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion
    from semantic_kernel.agents import ChatCompletionAgent
    
    # 1. Create kernel
    kernel = Kernel()
    
    # 2. Add service
    kernel.add_service(AzureChatCompletion(...))
    
    # 3. Create agent
    agent = ChatCompletionAgent(
        kernel=kernel,
        name="Agent",
        instructions="You are helpful"
    )
    
    Lines of code: ~15
    """)
    
    print("\n" + "-"*70)
    print("AUTOGEN (Medium complexity):")
    print("-"*70)
    print("""
    from autogen import ConversableAgent
    
    # 1. Configure LLM
    config_list = [{
        "model": "gpt-4o-mini",
        "api_key": "..."
    }]
    
    # 2. Create agent
    agent = ConversableAgent(
        name="Agent",
        system_message="You are helpful",
        llm_config={"config_list": config_list}
    )
    
    Lines of code: ~10
    """)
    
    print("\n" + "-"*70)
    print("AGENT FRAMEWORK (Simplest!):")
    print("-"*70)
    print("""
    from agent_framework.azure import AzureOpenAIChatClient
    from azure.identity import AzureCliCredential
    
    # 1. Create agent (one step!)
    agent = AzureOpenAIChatClient(
        credential=AzureCliCredential()
    ).create_agent(
        instructions="You are helpful"
    )
    
    Lines of code: ~6 ← SIMPLEST!
    """)
    
    print("\n💡 Agent Framework is the SIMPLEST!")


# ============================================================================
# EXAMPLE 5: Why Agent Framework is Different
# ============================================================================

async def example_5_why_different():
    """
    Understand what makes Agent Framework special.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Why Agent Framework is Different")
    print("="*70)
    
    print("\n🌟 WHAT MAKES AGENT FRAMEWORK SPECIAL:")
    print("""
    1️⃣  SIMPLEST CODE
        • Least lines of code
        • Clean, modern Python
        • Easy to understand
    
    2️⃣  WORKFLOWS (UNIQUE!)
        • Built-in workflow orchestration
        • Sequential, parallel, conditional
        • ONLY framework with this feature!
    
    3️⃣  MODERN DESIGN
        • Launched in 2024
        • Latest Python patterns
        • Type-safe and clean
    
    4️⃣  UNIFIED APPROACH
        • One way to do things
        • Consistent API
        • Less confusion
    
    5️⃣  PRODUCTION READY
        • From day 1
        • Built on proven patterns
        • Azure integration
    """)


# ============================================================================
# MAIN FUNCTION
# ============================================================================

async def main():
    """
    Run all examples.
    """
    print("\n" + "="*70)
    print("01 - BASIC CHATAGENT")
    print("Learning the foundation of Agent Framework")
    print("="*70)
    
    # Run examples
    await example_1_azure_openai()
    await example_2_azure_ai()
    await example_3_instructions()
    await example_4_comparison()
    await example_5_why_different()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ ChatAgent is the core building block
    ✅ Two options: Azure OpenAI or Azure AI
    ✅ create_agent() is super simple
    ✅ instructions define agent behavior
    ✅ Agent Framework is THE SIMPLEST framework
    ✅ It's Microsoft's newest (2024) approach
    
    📝 NEXT STEPS:
    ✓ Set up your Azure credentials (az login)
    ✓ Set environment variables
    ✓ Run: python 01_basic_chatagent.py
    ✓ Next lesson: 02_running_agent.py
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

