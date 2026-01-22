"""
Side-by-Side Comparison: Semantic Kernel vs AutoGen
====================================================

This file demonstrates the same agent scenario implemented in both frameworks
to highlight the differences in approach and philosophy.

Scenario: A weather assistant that can check weather and provide forecasts.
"""

import os
from typing import Annotated, Literal


print("\n" + "="*70)
print("SIDE-BY-SIDE COMPARISON: SEMANTIC KERNEL vs AUTOGEN")
print("="*70)


# ============================================================================
# SEMANTIC KERNEL IMPLEMENTATION
# ============================================================================
print("\n" + "-"*70)
print("SEMANTIC KERNEL IMPLEMENTATION")
print("-"*70 + "\n")

print("```python")
print("""
from semantic_kernel import Kernel
from semantic_kernel.agents import ChatCompletionAgent
from semantic_kernel.connectors.ai import FunctionChoiceBehavior
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion, AzureChatPromptExecutionSettings
from semantic_kernel.functions import kernel_function, KernelArguments

# Define a plugin with kernel functions
class WeatherPlugin:
    @kernel_function(description="Get the current weather for a location")
    def get_weather(self, location: str) -> str:
        return f"Weather in {location}: Sunny, 72°F"
    
    @kernel_function(description="Get 5-day forecast")
    def get_forecast(self, location: str) -> str:
        return f"Forecast for {location}: Sunny, Cloudy, Rainy, Sunny, Cloudy"

# Create Kernel
kernel = Kernel()
kernel.add_service(AzureChatCompletion())

# Configure function calling
settings = AzureChatPromptExecutionSettings()
settings.function_choice_behavior = FunctionChoiceBehavior.Auto()

# Add plugin to kernel
kernel.add_plugin(WeatherPlugin(), plugin_name="WeatherPlugin")

# Create agent
agent = ChatCompletionAgent(
    kernel=kernel,
    name="WeatherAgent",
    instructions="You are a weather assistant. Use weather functions to help users.",
    arguments=KernelArguments(settings=settings),
)

# Alternative: Direct plugin specification
agent = ChatCompletionAgent(
    service=AzureChatCompletion(),
    name="WeatherAgent",
    instructions="You are a weather assistant.",
    plugins=[WeatherPlugin()],
)
""")
print("```")

print("\n📊 Semantic Kernel Characteristics:")
print("  ✓ Plugin-based architecture")
print("  ✓ Kernel as central orchestrator")
print("  ✓ @kernel_function decorator")
print("  ✓ FunctionChoiceBehavior for auto-invocation")
print("  ✓ KernelArguments for configuration")
print("  ✓ Production-ready, stable API")


# ============================================================================
# AUTOGEN IMPLEMENTATION
# ============================================================================
print("\n" + "-"*70)
print("AUTOGEN IMPLEMENTATION")
print("-"*70 + "\n")

print("```python")
print("""
from autogen import ConversableAgent
from typing import Annotated

# Define tool functions
def get_weather(location: Annotated[str, "City and state"]) -> str:
    return f"Weather in {location}: Sunny, 72°F"

def get_forecast(location: Annotated[str, "City and state"]) -> str:
    return f"Forecast for {location}: Sunny, Cloudy, Rainy, Sunny, Cloudy"

# Configuration
config_list = [{"model": "gpt-4", "api_key": os.getenv("OPENAI_API_KEY")}]

# Create assistant agent
assistant = ConversableAgent(
    name="WeatherAssistant",
    system_message="You are a weather assistant. Use weather tools to help users. Say TERMINATE when done.",
    llm_config={"config_list": config_list},
)

# Create user proxy agent
user_proxy = ConversableAgent(
    name="UserProxy",
    llm_config=False,
    is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", ""),
    human_input_mode="NEVER",
)

# Register tools
assistant.register_for_llm(name="get_weather", description="Get current weather")(get_weather)
assistant.register_for_llm(name="get_forecast", description="Get 5-day forecast")(get_forecast)
user_proxy.register_for_execution(name="get_weather")(get_weather)
user_proxy.register_for_execution(name="get_forecast")(get_forecast)

# Start conversation
user_proxy.initiate_chat(assistant, message="What's the weather in Seattle?")
""")
print("```")

print("\n📊 AutoGen Characteristics:")
print("  ✓ Agent-to-agent communication")
print("  ✓ Separate LLM agent and execution agent")
print("  ✓ register_for_llm() / register_for_execution() pattern")
print("  ✓ initiate_chat() for conversation")
print("  ✓ Flexible termination conditions")
print("  ✓ Research-oriented, experimental")


# ============================================================================
# KEY DIFFERENCES
# ============================================================================
print("\n" + "="*70)
print("KEY DIFFERENCES")
print("="*70 + "\n")

differences = [
    {
        "Aspect": "Architecture",
        "Semantic Kernel": "Kernel-centric with Plugins",
        "AutoGen": "Agent-centric with direct communication"
    },
    {
        "Aspect": "Function Calling",
        "Semantic Kernel": "@kernel_function + FunctionChoiceBehavior",
        "AutoGen": "register_for_llm() + register_for_execution()"
    },
    {
        "Aspect": "Agent Types",
        "Semantic Kernel": "5+ specialized types (ChatCompletion, Assistant, etc.)",
        "AutoGen": "Primarily ConversableAgent"
    },
    {
        "Aspect": "Conversation",
        "Semantic Kernel": "Thread-based with AgentThread",
        "AutoGen": "initiate_chat() between agents"
    },
    {
        "Aspect": "Orchestration",
        "Semantic Kernel": "Pre-built patterns (Concurrent, Sequential, etc.)",
        "AutoGen": "Custom patterns via agent communication"
    },
    {
        "Aspect": "Execution",
        "Semantic Kernel": "Kernel executes functions automatically",
        "AutoGen": "User proxy agent executes functions"
    },
    {
        "Aspect": "Maturity",
        "Semantic Kernel": "Production-ready, stable",
        "AutoGen": "Research-oriented, evolving"
    },
    {
        "Aspect": "Use Case",
        "Semantic Kernel": "Enterprise applications",
        "AutoGen": "Research and prototyping"
    },
]

# Print comparison table
print(f"{'Aspect':<20} | {'Semantic Kernel':<35} | {'AutoGen':<35}")
print("-" * 95)
for diff in differences:
    print(f"{diff['Aspect']:<20} | {diff['Semantic Kernel']:<35} | {diff['AutoGen']:<35}")


# ============================================================================
# CODE COMPARISON
# ============================================================================
print("\n" + "="*70)
print("CODE COMPARISON: CREATING A BASIC AGENT")
print("="*70 + "\n")

print("Semantic Kernel (3 ways):")
print("-" * 70)
print("""
# Method 1: Direct service
agent = ChatCompletionAgent(
    service=AzureChatCompletion(),
    name="Agent",
    instructions="You are helpful.",
)

# Method 2: With Kernel
kernel = Kernel()
kernel.add_service(AzureChatCompletion())
agent = ChatCompletionAgent(
    kernel=kernel,
    name="Agent",
    instructions="You are helpful.",
)

# Method 3: With Plugins
agent = ChatCompletionAgent(
    service=AzureChatCompletion(),
    name="Agent",
    instructions="You are helpful.",
    plugins=[MyPlugin()],
)
""")

print("\nAutoGen:")
print("-" * 70)
print("""
config_list = [{"model": "gpt-4", "api_key": "..."}]

agent = ConversableAgent(
    name="Agent",
    system_message="You are helpful.",
    llm_config={"config_list": config_list},
)
""")


# ============================================================================
# WHEN TO USE WHICH
# ============================================================================
print("\n" + "="*70)
print("WHEN TO USE WHICH FRAMEWORK")
print("="*70 + "\n")

print("Use SEMANTIC KERNEL when you need:")
print("  ✓ Production deployment with enterprise support")
print("  ✓ Stable APIs with non-breaking changes")
print("  ✓ Integration with Azure services")
print("  ✓ Pre-built orchestration patterns")
print("  ✓ Multiple programming languages (C#, Python, Java)")
print("  ✓ Plugin-based extensibility")
print("  ✓ Consistent, predictable behavior")

print("\nUse AUTOGEN when you need:")
print("  ✓ Research and experimentation")
print("  ✓ Rapid prototyping of new patterns")
print("  ✓ Maximum flexibility in agent communication")
print("  ✓ Cutting-edge features before production")
print("  ✓ Custom multi-agent workflows")
print("  ✓ Human-in-the-loop experimentation")
print("  ✓ Exploring new collaboration patterns")


# ============================================================================
# EVOLUTION PATH
# ============================================================================
print("\n" + "="*70)
print("EVOLUTION PATH: AUTOGEN → SEMANTIC KERNEL")
print("="*70 + "\n")

print("Microsoft's Approach:")
print("  1. AutoGen: Research and innovation")
print("  2. Experimentation: Test patterns in real scenarios")
print("  3. Validation: Identify production-worthy features")
print("  4. Semantic Kernel: Productionize proven patterns")
print("  5. Enterprise: Stable, supported, non-breaking")

print("\nExample: Magentic-One")
print("  • Invented in AutoGen (Microsoft Research)")
print("  • Proven effective for complex multi-agent tasks")
print("  • Now available in Semantic Kernel as 'Magentic' orchestration")
print("  • Production-ready with enterprise support")


# ============================================================================
# INTEROPERABILITY
# ============================================================================
print("\n" + "="*70)
print("INTEROPERABILITY")
print("="*70 + "\n")

print("Azure AI Agent Service works with BOTH frameworks:")
print("  • Semantic Kernel: Native integration")
print("  • AutoGen: Wire-compatible with Assistants API")
print("  • Can use both in the same project for different purposes")

print("\nBest Practice:")
print("  • Use AutoGen for R&D and pattern exploration")
print("  • Use Semantic Kernel for production deployment")
print("  • Leverage insights from AutoGen in Semantic Kernel implementations")


# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "="*70)
print("SUMMARY")
print("="*70 + "\n")

print("Semantic Kernel:")
print("  Philosophy: 'Production-ready enterprise AI orchestration'")
print("  Tagline: 'Build reliable, maintainable AI applications'")
print("  Best for: Enterprise applications, stable deployments")

print("\nAutoGen:")
print("  Philosophy: 'Explore the future of multi-agent AI'")
print("  Tagline: 'Experiment with cutting-edge agent patterns'")
print("  Best for: Research, prototyping, innovation")

print("\nThey are COMPLEMENTARY, not competing:")
print("  • AutoGen pushes boundaries")
print("  • Semantic Kernel brings stability")
print("  • Together they form Microsoft's complete AI agent strategy")

print("\n" + "="*70)
print("END OF COMPARISON")
print("="*70 + "\n")


