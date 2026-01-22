"""
================================================================================
SEMANTIC KERNEL - ALL-IN-ONE COMPLETE EXAMPLE
================================================================================

This ONE program demonstrates ALL concepts from lessons 01-06:

✓ 01 - Kernel creation and configuration
✓ 02 - Creating agents
✓ 03 - Single function/plugin
✓ 04 - Multiple plugins
✓ 05 - Function calling strategies
✓ 06 - Chat history management

Run this ONE file to see everything Semantic Kernel can do!

TIME: 15 minutes | DIFFICULTY: ⭐⭐⭐

================================================================================
"""

import asyncio
import os
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion
from semantic_kernel.agents import ChatCompletionAgent
from semantic_kernel.contents import ChatHistory
from semantic_kernel.functions import kernel_function
from semantic_kernel.connectors.ai.function_choice_behavior import FunctionChoiceBehavior


# ============================================================================
# PART 1: CREATE THE KERNEL (Lesson 01)
# ============================================================================
"""
The Kernel is the BRAIN - it coordinates everything!
"""

def create_kernel():
    """Create and configure the kernel with AI service."""
    print("\n" + "="*70)
    print("PART 1: Creating the Kernel")
    print("="*70)
    
    # Create kernel
    kernel = Kernel()
    
    # Add Azure OpenAI service
    kernel.add_service(
        AzureChatCompletion(
            deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
            service_id="chat"
        )
    )
    
    print("✅ Kernel created and configured!")
    print(f"   Services: {len(kernel.services)} (Azure OpenAI)")
    
    return kernel


# ============================================================================
# PART 2: CREATE PLUGINS WITH FUNCTIONS (Lessons 03 & 04)
# ============================================================================
"""
Plugins are TOOLBOXES - collections of functions agents can use.
"""

# Plugin 1: Math operations
class MathPlugin:
    """Math operations plugin."""
    
    @kernel_function(name="add", description="Add two numbers")
    def add(self, a: int, b: int) -> int:
        """Add two numbers together."""
        result = a + b
        print(f"   🔧 MathPlugin.add({a}, {b}) = {result}")
        return result
    
    @kernel_function(name="multiply", description="Multiply two numbers")
    def multiply(self, a: int, b: int) -> int:
        """Multiply two numbers."""
        result = a * b
        print(f"   🔧 MathPlugin.multiply({a}, {b}) = {result}")
        return result
    
    @kernel_function(name="power", description="Raise a to the power of b")
    def power(self, a: int, b: int) -> int:
        """Calculate a to the power of b."""
        result = a ** b
        print(f"   🔧 MathPlugin.power({a}, {b}) = {result}")
        return result


# Plugin 2: Text operations
class TextPlugin:
    """Text manipulation plugin."""
    
    @kernel_function(name="uppercase", description="Convert text to uppercase")
    def uppercase(self, text: str) -> str:
        """Convert text to uppercase."""
        result = text.upper()
        print(f"   🔧 TextPlugin.uppercase('{text}') = '{result}'")
        return result
    
    @kernel_function(name="reverse", description="Reverse text")
    def reverse(self, text: str) -> str:
        """Reverse the text."""
        result = text[::-1]
        print(f"   🔧 TextPlugin.reverse('{text}') = '{result}'")
        return result
    
    @kernel_function(name="count_words", description="Count words in text")
    def count_words(self, text: str) -> int:
        """Count the number of words."""
        result = len(text.split())
        print(f"   🔧 TextPlugin.count_words('{text}') = {result}")
        return result


# Plugin 3: Information retrieval (simulated)
class InfoPlugin:
    """Information retrieval plugin."""
    
    @kernel_function(name="get_weather", description="Get weather for a city")
    def get_weather(self, city: str) -> str:
        """Get weather information (simulated)."""
        # Simulated - in real use, call weather API
        result = f"Weather in {city}: 22°C and sunny"
        print(f"   🔧 InfoPlugin.get_weather('{city}') = '{result}'")
        return result
    
    @kernel_function(name="get_time", description="Get current time")
    def get_time(self) -> str:
        """Get current time (simulated)."""
        from datetime import datetime
        result = datetime.now().strftime("%H:%M:%S")
        print(f"   🔧 InfoPlugin.get_time() = '{result}'")
        return result


# ============================================================================
# PART 3: ADD PLUGINS TO KERNEL (Lesson 04)
# ============================================================================

def add_plugins_to_kernel(kernel: Kernel):
    """Add all plugins to the kernel."""
    print("\n" + "="*70)
    print("PART 2: Adding Plugins to Kernel")
    print("="*70)
    
    # Add all plugins
    kernel.add_plugin(MathPlugin(), plugin_name="Math")
    kernel.add_plugin(TextPlugin(), plugin_name="Text")
    kernel.add_plugin(InfoPlugin(), plugin_name="Info")
    
    print("✅ Added 3 plugins to kernel!")
    print("   1. Math: add, multiply, power")
    print("   2. Text: uppercase, reverse, count_words")
    print("   3. Info: get_weather, get_time")
    print(f"\n   Total functions available: {len(kernel.plugins)} plugins")


# ============================================================================
# PART 4: CREATE THE AGENT (Lesson 02)
# ============================================================================
"""
The Agent is the AI - it thinks and decides what to do!
"""

def create_agent(kernel: Kernel):
    """Create a ChatCompletionAgent."""
    print("\n" + "="*70)
    print("PART 3: Creating the Agent")
    print("="*70)
    
    agent = ChatCompletionAgent(
        kernel=kernel,
        name="SmartAssistant",
        instructions=(
            "You are a helpful AI assistant with access to multiple tools. "
            "You can perform math operations, manipulate text, and get information. "
            "Use the appropriate tools to help users with their requests. "
            "Always explain what you're doing."
        ),
        service_id="chat"
    )
    
    print("✅ Agent created!")
    print(f"   Name: {agent.name}")
    print(f"   Has access to: {len(kernel.plugins)} plugins")
    
    return agent


# ============================================================================
# PART 5: FUNCTION CALLING MODES (Lesson 05)
# ============================================================================
"""
Function calling controls HOW the agent uses functions.
"""

async def demonstrate_function_calling_modes(agent, history):
    """Show different function calling strategies."""
    print("\n" + "="*70)
    print("PART 4: Function Calling Strategies")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # MODE 1: AUTO (Let AI decide)
    # -----------------------------------------------------------------------
    print("\n🤖 Mode 1: AUTO (AI decides when to use functions)")
    print("-" * 70)
    
    history.add_user_message("What is 25 multiplied by 4?")
    
    response = await agent.invoke(
        history=history,
        settings={
            "function_choice_behavior": FunctionChoiceBehavior.Auto()
        }
    )
    
    async for message in response:
        print(f"Agent: {message.content}")
    
    print("💡 AUTO mode: Agent automatically called Math.multiply!")
    
    # -----------------------------------------------------------------------
    # MODE 2: REQUIRED (Force function use)
    # -----------------------------------------------------------------------
    print("\n🔧 Mode 2: REQUIRED (Force specific functions)")
    print("-" * 70)
    
    history.add_user_message("Convert 'hello' to uppercase")
    
    response = await agent.invoke(
        history=history,
        settings={
            "function_choice_behavior": FunctionChoiceBehavior.Required(
                filters={"included_plugins": ["Text"]}
            )
        }
    )
    
    async for message in response:
        print(f"Agent: {message.content}")
    
    print("💡 REQUIRED mode: Agent MUST use Text plugin functions!")
    
    # -----------------------------------------------------------------------
    # MODE 3: NONE (No function calling)
    # -----------------------------------------------------------------------
    print("\n💬 Mode 3: NONE (No functions, just chat)")
    print("-" * 70)
    
    history.add_user_message("Tell me a fun fact about Python programming")
    
    response = await agent.invoke(
        history=history,
        settings={
            "function_choice_behavior": FunctionChoiceBehavior.NoneInvoke()
        }
    )
    
    async for message in response:
        print(f"Agent: {message.content}")
    
    print("💡 NONE mode: Agent just talks, doesn't use functions!")


# ============================================================================
# PART 6: CHAT HISTORY (Lesson 06)
# ============================================================================
"""
Chat History = Memory - the agent remembers the conversation!
"""

async def demonstrate_chat_history(agent):
    """Show multi-turn conversation with memory."""
    print("\n" + "="*70)
    print("PART 5: Chat History (Multi-turn Conversation)")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # Create chat history
    # -----------------------------------------------------------------------
    history = ChatHistory()
    
    # System message (optional but recommended)
    history.add_system_message(
        "You are a helpful math tutor. Remember what the user tells you."
    )
    
    print("✅ Created ChatHistory")
    
    # -----------------------------------------------------------------------
    # Turn 1: User introduces themselves
    # -----------------------------------------------------------------------
    print("\n📝 Turn 1: Introduction")
    print("-" * 70)
    
    history.add_user_message("Hi! My name is Alice and I'm learning math.")
    
    response = await agent.invoke(
        history=history,
        settings={"function_choice_behavior": FunctionChoiceBehavior.Auto()}
    )
    
    async for message in response:
        print(f"Agent: {message.content}")
    
    # -----------------------------------------------------------------------
    # Turn 2: Ask a question (agent should remember name)
    # -----------------------------------------------------------------------
    print("\n📝 Turn 2: Question (should remember name)")
    print("-" * 70)
    
    history.add_user_message("What is 12 + 8?")
    
    response = await agent.invoke(
        history=history,
        settings={"function_choice_behavior": FunctionChoiceBehavior.Auto()}
    )
    
    async for message in response:
        print(f"Agent: {message.content}")
    
    # -----------------------------------------------------------------------
    # Turn 3: Follow-up (tests memory)
    # -----------------------------------------------------------------------
    print("\n📝 Turn 3: Follow-up (tests memory)")
    print("-" * 70)
    
    history.add_user_message("What's my name again?")
    
    response = await agent.invoke(
        history=history,
        settings={"function_choice_behavior": FunctionChoiceBehavior.Auto()}
    )
    
    async for message in response:
        print(f"Agent: {message.content}")
    
    print("\n💡 ChatHistory enables the agent to remember context!")
    print(f"   Total messages in history: {len(history.messages)}")
    
    return history


# ============================================================================
# PART 7: COMPLEX MULTI-FUNCTION SCENARIO
# ============================================================================

async def demonstrate_complex_scenario(agent, history):
    """Show agent using multiple functions intelligently."""
    print("\n" + "="*70)
    print("PART 6: Complex Multi-Function Scenario")
    print("="*70)
    
    print("\n🎯 Complex Task: Multi-step calculation with text manipulation")
    print("-" * 70)
    
    # Clear history for clean demo
    history.clear()
    history.add_system_message("You are a helpful assistant with math and text tools.")
    
    # Complex request requiring multiple function calls
    history.add_user_message(
        "First, calculate (10 + 5) * 2. "
        "Then convert the word 'hello' to uppercase. "
        "Finally, count the words in this sentence: 'AI is amazing'"
    )
    
    response = await agent.invoke(
        history=history,
        settings={"function_choice_behavior": FunctionChoiceBehavior.Auto()}
    )
    
    async for message in response:
        print(f"\nAgent: {message.content}")
    
    print("\n💡 The agent:")
    print("   1. Used Math.add and Math.multiply")
    print("   2. Used Text.uppercase")
    print("   3. Used Text.count_words")
    print("   4. Orchestrated everything automatically!")


# ============================================================================
# PART 8: REAL-WORLD EXAMPLE
# ============================================================================

async def demonstrate_real_world(agent):
    """A realistic customer service scenario."""
    print("\n" + "="*70)
    print("PART 7: Real-World Example - Customer Service Bot")
    print("="*70)
    
    # Create fresh history
    history = ChatHistory()
    history.add_system_message(
        "You are a customer service assistant. "
        "Help customers with information and calculations. "
        "Be friendly and professional."
    )
    
    print("\n🎬 Scenario: Customer needs help with order calculation")
    print("-" * 70)
    
    # Customer interaction
    history.add_user_message(
        "Hi! I want to order 3 items at $25 each. "
        "Can you calculate the total? "
        "Also, what's the weather like in London today?"
    )
    
    response = await agent.invoke(
        history=history,
        settings={"function_choice_behavior": FunctionChoiceBehavior.Auto()}
    )
    
    async for message in response:
        print(f"\n🤖 Agent: {message.content}")
    
    print("\n💡 The agent:")
    print("   ✓ Used Math.multiply to calculate order (3 × 25)")
    print("   ✓ Used Info.get_weather to check London weather")
    print("   ✓ Provided friendly, professional response")
    print("   ✓ All orchestrated automatically!")


# ============================================================================
# MAIN PROGRAM - RUNS ALL DEMONSTRATIONS
# ============================================================================

async def main():
    """
    Run the complete Semantic Kernel demonstration.
    Shows ALL concepts from lessons 01-06 in one program!
    """
    print("\n" + "="*70)
    print("SEMANTIC KERNEL - COMPLETE DEMONSTRATION")
    print("All concepts from lessons 01-06 in ONE program!")
    print("="*70)
    
    # Check for required environment variables
    if not os.getenv("AZURE_OPENAI_API_KEY"):
        print("\n⚠️  ERROR: Environment variables not set!")
        print("\nPlease set these variables:")
        print("  set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/")
        print("  set AZURE_OPENAI_API_KEY=your-api-key")
        print("  set AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o-mini")
        print("\nThen run this program again.\n")
        return
    
    try:
        # Part 1: Create Kernel
        kernel = create_kernel()
        
        # Part 2: Add Plugins
        add_plugins_to_kernel(kernel)
        
        # Part 3: Create Agent
        agent = create_agent(kernel)
        
        # Part 4: Function Calling Modes
        history = ChatHistory()
        await demonstrate_function_calling_modes(agent, history)
        
        # Part 5: Chat History (Multi-turn)
        await demonstrate_chat_history(agent)
        
        # Part 6: Complex Scenario
        new_history = ChatHistory()
        await demonstrate_complex_scenario(agent, new_history)
        
        # Part 7: Real-World Example
        await demonstrate_real_world(agent)
        
        # ===================================================================
        # SUMMARY
        # ===================================================================
        print("\n" + "="*70)
        print("🎉 COMPLETE! You've seen all Semantic Kernel concepts!")
        print("="*70)
        print("""
        ✅ Kernel - The orchestration engine
        ✅ Plugins - Organized function collections
        ✅ Functions - Individual tools (@kernel_function)
        ✅ Agent - The AI that uses everything
        ✅ Function Calling - AUTO, REQUIRED, NONE modes
        ✅ Chat History - Multi-turn conversation memory
        ✅ Real-world patterns - Production-ready code
        
        🎯 SEMANTIC KERNEL PATTERN:
        
        Kernel → Add Plugins → Create Agent → Chat with History
           ↓          ↓            ↓              ↓
         Brain    Toolboxes    The AI      Remembers context
        
        📊 WHAT YOU SAW:
        • 3 plugins with 9 functions total
        • Different function calling strategies
        • Multi-turn conversations
        • Complex multi-function orchestration
        • Real-world customer service example
        
        🚀 YOU'RE READY FOR:
        • Building production Semantic Kernel apps
        • Creating custom plugins
        • Complex multi-agent systems
        • Enterprise AI applications
        """)
        print("="*70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure:")
        print("  1. Environment variables are set correctly")
        print("  2. You have internet connection")
        print("  3. Your Azure OpenAI deployment is active")


# ============================================================================
# QUICK REFERENCE
# ============================================================================
"""
SEMANTIC KERNEL CHEAT SHEET:

1. CREATE KERNEL:
   kernel = Kernel()
   kernel.add_service(AzureChatCompletion(...))

2. CREATE PLUGIN:
   class MyPlugin:
       @kernel_function(name="my_func", description="...")
       def my_func(self, param: str) -> str:
           return result

3. ADD PLUGIN:
   kernel.add_plugin(MyPlugin(), plugin_name="MyPlugin")

4. CREATE AGENT:
   agent = ChatCompletionAgent(
       kernel=kernel,
       name="MyAgent",
       instructions="..."
   )

5. CREATE CHAT HISTORY:
   history = ChatHistory()
   history.add_user_message("Hello")

6. INVOKE AGENT:
   response = await agent.invoke(
       history=history,
       settings={"function_choice_behavior": FunctionChoiceBehavior.Auto()}
   )

THAT'S IT! The complete Semantic Kernel pattern! 🎓
"""


# ============================================================================
# RUN THE PROGRAM
# ============================================================================

if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════════════════════╗
    ║                                                                  ║
    ║           SEMANTIC KERNEL - ALL-IN-ONE EXAMPLE                   ║
    ║                                                                  ║
    ║  This program demonstrates EVERYTHING from lessons 01-06         ║
    ║                                                                  ║
    ║  ✓ Kernel creation                                               ║
    ║  ✓ Plugin system                                                 ║
    ║  ✓ Multiple plugins                                              ║
    ║  ✓ Agent creation                                                ║
    ║  ✓ Function calling modes                                        ║
    ║  ✓ Chat history                                                  ║
    ║  ✓ Real-world scenarios                                          ║
    ║                                                                  ║
    ╚══════════════════════════════════════════════════════════════════╝
    """)
    
    asyncio.run(main())

