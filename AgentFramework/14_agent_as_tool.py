"""
================================================================================
14 - Agent as Tool (BONUS Advanced Topic)
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ Using one agent as a tool for another agent
✓ Agent composition patterns
✓ Nested agent architectures
✓ Specialized agent delegation
✓ as_tool() method

CONCEPTS COVERED:
----------------
- Agent as function tool
- agent.as_tool() method
- Nested agents
- Agent specialization
- Composition patterns

TIME: 35 minutes | DIFFICULTY: ⭐⭐⭐⭐

🎭 BUILD AGENT TEAMS! 🎭

================================================================================
"""

import asyncio
import os
from typing import Annotated
from pydantic import Field
from azure.identity.aio import AzureCliCredential


# ============================================================================
# CONCEPT 1: What is Agent as Tool?
# ============================================================================
"""
AGENT AS TOOL = One agent can use another agent like a function!

Think of it like delegating to specialists:

    Main Agent (Generalist)
        ↓
    Calls Weather Agent (Specialist) as a tool
        ↓
    Weather Agent does its job
        ↓
    Returns result to Main Agent
        ↓
    Main Agent uses result in response

Example:
    User: "What's the weather in Paris and how do I say 'sunny' in French?"
    
    Main Agent thinks:
    1. "I need weather → call WeatherAgent as tool"
    2. "I need translation → call TranslationAgent as tool"
    3. Combine results

This is COMPOSITION - building complex agents from simple ones!
"""


# ============================================================================
# EXAMPLE 1: Simple Agent as Tool
# ============================================================================

async def example_1_simple_agent_tool():
    """
    Create one agent and use it as a tool for another.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Simple Agent as Tool")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("⚠️  Skipping (environment variables not set)")
        print("\nPattern:")
        print("""
        from agent_framework.azure import AzureOpenAIChatClient
        from azure.identity import AzureCliCredential
        
        # STEP 1: Create specialist agent
        weather_agent = chat_client.create_agent(
            name="WeatherAgent",
            description="An agent that answers weather questions",
            instructions="You answer questions about the weather.",
            tools=get_weather_function  # Regular function tool
        )
        
        # STEP 2: Create main agent using specialist as tool
        main_agent = chat_client.create_agent(
            instructions="You are a helpful assistant.",
            tools=weather_agent.as_tool()  # ← Agent as tool!
        )
        
        # STEP 3: Use main agent
        result = await main_agent.run("What's the weather in London?")
        # Main agent calls weather_agent internally!
        """)
        return
    
    from agent_framework.azure import AzureOpenAIChatClient
    
    # -----------------------------------------------------------------------
    # Create specialist weather agent
    # -----------------------------------------------------------------------
    async with AzureCliCredential() as credential:
        chat_client = AzureOpenAIChatClient(
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            credential=credential,
            ai_model_id=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini")
        )
        
        # Simple weather function
        def get_weather(city: Annotated[str, Field(description="City name")]) -> str:
            return f"Weather in {city}: 22°C and sunny"
        
        # Specialist agent
        weather_agent = chat_client.create_agent(
            name="WeatherSpecialist",
            description="Expert in weather information",
            instructions="You provide weather information for cities.",
            tools=get_weather
        )
        
        print("✅ Created WeatherSpecialist agent")
        
        # -----------------------------------------------------------------------
        # Create main agent that uses weather agent as tool
        # -----------------------------------------------------------------------
        main_agent = chat_client.create_agent(
            instructions="You are a helpful assistant. Use the WeatherSpecialist for weather questions.",
            tools=weather_agent.as_tool()  # ← Agent as tool!
        )
        
        print("✅ Created MainAgent with WeatherSpecialist as tool")
        
        # -----------------------------------------------------------------------
        # Test it
        # -----------------------------------------------------------------------
        print("\n🔄 Testing nested agents...")
        print("-" * 70)
        
        result = await main_agent.run("What's the weather in Tokyo?")
        print(f"Agent: {result.text}")
        
        print("-" * 70)
        print("\n📊 What happened:")
        print("   1. MainAgent received question")
        print("   2. MainAgent saw WeatherSpecialist tool")
        print("   3. MainAgent called WeatherSpecialist")
        print("   4. WeatherSpecialist processed internally")
        print("   5. WeatherSpecialist returned result")
        print("   6. MainAgent used result in response")
        print("\n   Agent delegation! 🎯")


# ============================================================================
# EXAMPLE 2: Multiple Specialist Agents
# ============================================================================

def example_2_multiple_specialists():
    """
    Main agent with multiple specialist agents as tools.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Multiple Specialist Agents")
    print("="*70)
    
    print("""
    PATTERN: Team of Specialists
    
    Main Agent (Coordinator)
        ├─→ Weather Agent (weather specialist)
        ├─→ Calendar Agent (scheduling specialist)
        ├─→ Email Agent (communication specialist)
        └─→ Calculator Agent (math specialist)
    
    CODE:
    
        # Create specialists
        weather_agent = chat_client.create_agent(
            name="WeatherAgent",
            instructions="Provide weather info",
            tools=get_weather
        )
        
        calendar_agent = chat_client.create_agent(
            name="CalendarAgent",
            instructions="Manage calendar",
            tools=[get_events, add_event]
        )
        
        email_agent = chat_client.create_agent(
            name="EmailAgent",
            instructions="Handle emails",
            tools=[send_email, read_email]
        )
        
        # Main agent with all specialists as tools
        main_agent = chat_client.create_agent(
            instructions="You are a personal assistant. Delegate to specialists.",
            tools=[
                weather_agent.as_tool(),
                calendar_agent.as_tool(),
                email_agent.as_tool()
            ]
        )
        
        # Use it
        result = await main_agent.run(
            "Check weather for tomorrow's meeting location "
            "and email the team"
        )
        
        # Main agent coordinates multiple specialists!
    
    BENEFITS:
    ✓ Each agent focused on one domain
    ✓ Easy to test individually
    ✓ Easy to update one without affecting others
    ✓ Clear separation of concerns
    ✓ Reusable specialists
    """)


# ============================================================================
# EXAMPLE 3: Customizing Agent Tools
# ============================================================================

def example_3_customization():
    """
    Customize how agent appears as a tool.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Customizing Agent Tools")
    print("="*70)
    
    print("""
    You can customize the tool interface!
    
    # Default
    tool = weather_agent.as_tool()
    # Tool name = agent name
    # Tool description = agent description
    
    # Customized
    tool = weather_agent.as_tool(
        name="WeatherLookup",          # Custom tool name
        description="Look up weather for any location",  # Custom description
        arg_name="query",               # Custom parameter name
        arg_description="Weather query"  # Custom parameter description
    )
    
    WHY CUSTOMIZE?
    • Better names for clarity
    • More descriptive for LLM
    • Match your naming conventions
    • Improve tool selection accuracy
    
    EXAMPLE:
    
        # Generic
        weather_agent.as_tool()
        → Tool: "WeatherAgent(message: str)"
        
        # Specific
        weather_agent.as_tool(
            name="get_current_weather",
            arg_name="location"
        )
        → Tool: "get_current_weather(location: str)"
        
    The LLM understands the customized version better!
    """)


# ============================================================================
# EXAMPLE 4: Agent Composition Patterns
# ============================================================================

def example_4_composition_patterns():
    """
    Common patterns for agent composition.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Agent Composition Patterns")
    print("="*70)
    
    print("""
    📊 COMPOSITION PATTERNS:
    
    1️⃣  DELEGATION (Main → Specialists)
        Main Agent
        ├→ Specialist A
        ├→ Specialist B
        └→ Specialist C
        
        Use: Different domains (weather, calendar, email)
    
    2️⃣  CHAIN (Sequential specialists)
        Agent A → Agent B → Agent C
        
        Use: Multi-stage processing
        Example: Research Agent → Analysis Agent → Report Agent
    
    3️⃣  HIERARCHICAL (Manager → Teams)
        Manager Agent
        ├→ Tech Team Agent
        │  ├→ Frontend Agent
        │  └→ Backend Agent
        └→ Content Team Agent
           ├→ Writer Agent
           └→ Editor Agent
        
        Use: Large organizations, complex delegation
    
    4️⃣  PEER (Agents as tools for each other)
        Agent A ⟷ Agent B
        (Each can use the other)
        
        Use: Collaborative problem solving
    
    
    Agent Framework makes all these patterns easy! 🎉
    """)


# ============================================================================
# EXAMPLE 5: When to Use Agent as Tool
# ============================================================================

def example_5_when_to_use():
    """
    Decision guide for using agents as tools.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: When to Use Agent as Tool")
    print("="*70)
    
    print("""
    ✅ USE AGENT AS TOOL WHEN:
    
    ✓ You have domain specialists
      Example: Weather agent, Calendar agent
    
    ✓ You want to reuse agents
      Example: Use weather agent in multiple main agents
    
    ✓ You need complex tool behavior
      Example: Tool needs its own conversation context
    
    ✓ You want modularity
      Example: Update weather agent without touching main agent
    
    ✓ You need agent-level features
      Example: Specialist needs its own memory, tools
    
    
    ❌ DON'T USE WHEN:
    
    ✗ Simple function is enough
      Example: Just getting current time → use function
    
    ✗ No need for conversation
      Example: Math calculation → use function
    
    ✗ Adds unnecessary complexity
      Example: Single-use, simple operation
    
    
    RULE OF THUMB:
    • Simple deterministic logic → Function tool
    • Complex AI-powered logic → Agent as tool
    """)


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("14 - AGENT AS TOOL (BONUS)")
    print("Nested agents and composition")
    print("="*70)
    
    await example_1_simple_agent_tool()
    example_2_multiple_specialists()
    example_3_customization()
    example_4_composition_patterns()
    example_5_when_to_use()
    example_6_comparison()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ Agents can be tools for other agents
    ✅ agent.as_tool() converts agent to tool
    ✅ Build specialist teams
    ✅ Delegation and composition patterns
    ✅ Customize tool interface
    ✅ Modular and reusable
    
    📝 NEXT STEPS:
    ✓ Run: python 14_agent_as_tool.py
    ✓ Next: 15_code_interpreter.py (execute code!)
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

