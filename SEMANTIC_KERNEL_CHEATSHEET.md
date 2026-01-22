# 🧠 Semantic Kernel - Complete Cheatsheet

**The Enterprise AI Orchestration Framework**

---

## 📋 Quick Reference Card

| Component | What It Does | When To Use |
|-----------|--------------|-------------|
| **Kernel** | Central orchestrator | Always - it's the foundation |
| **Agents** | Autonomous AI entities | Multi-turn conversations, complex tasks |
| **Plugins** | Reusable functions | Extend agent capabilities |
| **Orchestration** | Multi-agent coordination | Complex workflows |
| **Prompts** | Templated instructions | Dynamic agent behavior |

---

## 🏗️ Core Architecture

```
┌─────────────────────────────────────────────────────┐
│                   YOUR APPLICATION                  │
└─────────────────────┬───────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────┐
│                    KERNEL                           │
│  ┌────────────────────────────────────────────┐    │
│  │         AI Services                        │    │
│  │  (OpenAI, Azure OpenAI, Hugging Face...)   │    │
│  └────────────────────────────────────────────┘    │
│  ┌────────────────────────────────────────────┐    │
│  │         Plugins (Functions)                │    │
│  │  (WeatherPlugin, EmailPlugin, etc.)        │    │
│  └────────────────────────────────────────────┘    │
│  ┌────────────────────────────────────────────┐    │
│  │         Memory & State                     │    │
│  │  (ChatHistory, AgentThread)                │    │
│  └────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────┘
```

---

## 1️⃣ KERNEL - The Foundation

### Creating a Kernel

```python
from semantic_kernel import Kernel

# Simple kernel
kernel = Kernel()

# With AI service
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion

kernel = Kernel()
kernel.add_service(AzureChatCompletion(
    deployment_name="gpt-4",
    endpoint="...",
    api_key="..."
))
```

### What Kernel Provides

| Feature | Purpose |
|---------|---------|
| **Service Management** | Add/configure AI services |
| **Plugin Registry** | Register and manage plugins |
| **Execution Context** | Run prompts and functions |
| **Dependency Injection** | Share resources across components |

---

## 2️⃣ AGENTS - 5 Types

### Agent Type Matrix

| Agent Type | Backend | Use Case | Stateful? |
|------------|---------|----------|-----------|
| **ChatCompletionAgent** | Chat Completion API | General purpose | No* |
| **OpenAIAssistantAgent** | OpenAI Assistants | Advanced features | Yes |
| **AzureAIAgent** | Azure AI Foundry | Azure integration | Yes |
| **OpenAIResponsesAgent** | Responses API | Structured output | Yes |
| **CopilotStudioAgent** | Copilot Studio | M365 integration | Yes |

*Can use AgentThread for state management

### Creating Agents - Quick Reference

```python
from semantic_kernel.agents import ChatCompletionAgent

# Method 1: Direct service
agent = ChatCompletionAgent(
    service=AzureChatCompletion(),
    name="AgentName",
    instructions="You are helpful."
)

# Method 2: With Kernel
agent = ChatCompletionAgent(
    kernel=kernel,
    name="AgentName",
    instructions="You are helpful."
)

# Method 3: With Plugins
agent = ChatCompletionAgent(
    service=AzureChatCompletion(),
    name="AgentName",
    instructions="You are helpful.",
    plugins=[MyPlugin()]
)

# Method 4: With Templated Instructions
agent = ChatCompletionAgent(
    service=AzureChatCompletion(),
    name="StoryTeller",
    instructions="Tell a story about {{$topic}} that is {{$length}} sentences.",
    arguments=KernelArguments(topic="pirates", length="3")
)
```

---

## 3️⃣ PLUGINS - Extending Capabilities

### Creating a Plugin

```python
from typing import Annotated
from semantic_kernel.functions import kernel_function

class WeatherPlugin:
    """Weather information plugin."""
    
    @kernel_function(description="Get current weather for a location")
    def get_weather(
        self, 
        location: Annotated[str, "City and state, e.g. Seattle, WA"]
    ) -> Annotated[str, "Current weather"]:
        """Get weather for a location."""
        # Your implementation
        return f"Weather in {location}: Sunny, 72°F"
    
    @kernel_function(description="Get 5-day forecast")
    def get_forecast(
        self,
        location: Annotated[str, "City and state"]
    ) -> Annotated[str, "5-day forecast"]:
        """Get forecast."""
        return f"Forecast for {location}: Sun, Cloud, Rain, Sun, Cloud"
```

### Adding Plugins to Kernel/Agent

```python
# Add to Kernel
kernel.add_plugin(WeatherPlugin(), plugin_name="Weather")

# Add to Agent (Method 1: via Kernel)
kernel.add_plugin(WeatherPlugin(), plugin_name="Weather")
agent = ChatCompletionAgent(kernel=kernel, ...)

# Add to Agent (Method 2: Direct)
agent = ChatCompletionAgent(
    service=AzureChatCompletion(),
    plugins=[WeatherPlugin()]
)
```

### Plugin Function Decorators

```python
@kernel_function(
    description="Clear description for LLM",  # Required
    name="custom_name"  # Optional, defaults to function name
)
def my_function(
    self,
    param: Annotated[Type, "Description for LLM"]
) -> Annotated[ReturnType, "Return description"]:
    pass
```

---

## 4️⃣ FUNCTION CALLING - Auto-Execution

### Enabling Function Calling

```python
from semantic_kernel.connectors.ai import FunctionChoiceBehavior
from semantic_kernel.connectors.ai.open_ai import AzureChatPromptExecutionSettings

# Create settings
settings = AzureChatPromptExecutionSettings()

# Auto invoke all functions
settings.function_choice_behavior = FunctionChoiceBehavior.Auto()

# Auto invoke specific functions
settings.function_choice_behavior = FunctionChoiceBehavior.Auto(
    filters={"included_functions": ["get_weather", "get_forecast"]}
)

# Pass to agent
agent = ChatCompletionAgent(
    kernel=kernel,
    arguments=KernelArguments(settings=settings)
)
```

### Function Choice Behaviors

| Behavior | Description | Use Case |
|----------|-------------|----------|
| `Auto()` | Automatically invoke functions | Most common |
| `Auto(filters={...})` | Selective auto-invoke | Control which functions |
| `Required()` | Force function call | Structured output |
| `None()` | No function calling | Simple responses |

---

## 5️⃣ ORCHESTRATION - Multi-Agent Patterns

### Pre-Built Orchestration Patterns

| Pattern | How It Works | Best For |
|---------|--------------|----------|
| **Concurrent** | All agents work in parallel | Independent subtasks, parallel analysis |
| **Sequential** | Agent A → Agent B → Agent C | Pipelines, step-by-step workflows |
| **Handoff** | Dynamic agent switching | Expert systems, escalation |
| **Group Chat** | Agents in shared conversation | Collaborative problem-solving |
| **Magentic** | Manager coordinates specialists | Complex, open-ended tasks |

### Pattern Examples

```python
from semantic_kernel.agents import AgentGroupChat
from semantic_kernel.agents.strategies import (
    KernelFunctionSelectionStrategy,
    DefaultTerminationStrategy
)

# Create agents
reviewer = ChatCompletionAgent(kernel=kernel, name="Reviewer", ...)
writer = ChatCompletionAgent(kernel=kernel, name="Writer", ...)

# Group Chat with Strategy
chat = AgentGroupChat(
    agents=[reviewer, writer],
    selection_strategy=KernelFunctionSelectionStrategy(...),
    termination_strategy=DefaultTerminationStrategy(maximum_iterations=10)
)

# Invoke the chat
async for response in chat.invoke():
    print(f"{response.name}: {response.content}")
```

---

## 6️⃣ CONVERSATION MANAGEMENT

### ChatHistory - Managing Context

```python
from semantic_kernel.contents import ChatHistory

# Create chat history
history = ChatHistory()

# Add messages
history.add_user_message("Hello!")
history.add_assistant_message("Hi there!")
history.add_system_message("You are helpful.")

# Get messages
messages = history.messages

# Clear history
history.clear()
```

### AgentThread - Stateful Conversations

```python
# Some agents provide threads for state management
thread = agent.create_thread()  # For stateful agents like OpenAIAssistantAgent

# Use thread across multiple calls
response1 = await agent.invoke("My name is Alice", thread)
response2 = await agent.invoke("What's my name?", thread)  # Remembers context
```

---

## 7️⃣ PROMPTS & TEMPLATING

### Prompt Template Syntax

```python
# Variables: {{$variable_name}}
instructions = "You are an expert in {{$domain}}."

# Functions: {{plugin.function}}
instructions = "Current time: {{time.now}}"

# Combined
prompt = """
You are an expert in {{$domain}}.
User question: {{$input}}
Current weather: {{weather.get_weather location=$location}}
"""
```

### Using Templates in Agents

```python
# Template parameters in instructions
agent = ChatCompletionAgent(
    service=AzureChatCompletion(),
    name="Expert",
    instructions="You are an expert in {{$domain}}. Answer questions about {{$topic}}.",
    arguments=KernelArguments(
        domain="artificial intelligence",
        topic="machine learning"
    )
)
```

### Creating Prompt Functions

```python
from semantic_kernel.functions import KernelFunctionFromPrompt

# Create a prompt function
summarize = KernelFunctionFromPrompt(
    function_name="summarize",
    prompt="Summarize the following text in {{$length}} sentences:\n{{$input}}",
    description="Summarizes text to specified length"
)

# Add to kernel
kernel.add_function(
    plugin_name="TextPlugin",
    function=summarize
)
```

---

## 8️⃣ CONTENT TYPES - Message Handling

### Core Content Types

```python
from semantic_kernel.contents import (
    ChatMessageContent,      # Single message
    ChatHistory,            # Message collection
    StreamingChatMessageContent,  # Streaming message
    FileReferenceContent,   # File reference
    AnnotationContent,      # Annotations
)

# Creating messages
from semantic_kernel.contents import AuthorRole

message = ChatMessageContent(
    role=AuthorRole.USER,
    content="Hello, world!"
)

# Agent responses are ChatMessageContent
response = await agent.invoke("Hello")
print(response.content)  # Access content
print(response.role)     # Access role
```

---

## 9️⃣ EXECUTION SETTINGS - Fine Control

### Common Settings

```python
from semantic_kernel.connectors.ai.open_ai import AzureChatPromptExecutionSettings

settings = AzureChatPromptExecutionSettings(
    # Model parameters
    temperature=0.7,              # Creativity (0.0 - 2.0)
    top_p=0.9,                   # Nucleus sampling
    max_tokens=1000,             # Max response length
    
    # Function calling
    function_choice_behavior=FunctionChoiceBehavior.Auto(),
    
    # Service selection
    service_id="my-service",     # Use specific service
    
    # Response format
    response_format={"type": "json_object"}  # For JSON responses
)

# Use in agent
agent = ChatCompletionAgent(
    kernel=kernel,
    arguments=KernelArguments(settings=settings)
)
```

---

## 🔟 COMMON PATTERNS & RECIPES

### Pattern 1: Simple Question-Answer

```python
kernel = Kernel()
kernel.add_service(AzureChatCompletion())

agent = ChatCompletionAgent(
    kernel=kernel,
    name="Assistant",
    instructions="You are helpful."
)

# Single turn
response = await agent.invoke("What is 2+2?")
```

### Pattern 2: Agent with Tools

```python
class CalculatorPlugin:
    @kernel_function(description="Add two numbers")
    def add(self, a: int, b: int) -> int:
        return a + b

kernel = Kernel()
kernel.add_service(AzureChatCompletion())
kernel.add_plugin(CalculatorPlugin(), "Math")

settings = AzureChatPromptExecutionSettings()
settings.function_choice_behavior = FunctionChoiceBehavior.Auto()

agent = ChatCompletionAgent(
    kernel=kernel,
    arguments=KernelArguments(settings=settings)
)
```

### Pattern 3: Multi-Agent Collaboration

```python
# Create specialized agents
researcher = ChatCompletionAgent(
    kernel=kernel,
    name="Researcher",
    instructions="Research and gather information."
)

writer = ChatCompletionAgent(
    kernel=kernel,
    name="Writer",
    instructions="Write content based on research."
)

# Orchestrate
chat = AgentGroupChat(
    agents=[researcher, writer],
    termination_strategy=DefaultTerminationStrategy(maximum_iterations=5)
)

async for response in chat.invoke():
    print(f"{response.name}: {response.content}")
```

### Pattern 4: RAG (Retrieval Augmented Generation)

```python
class DocumentPlugin:
    @kernel_function(description="Search documents")
    def search_docs(self, query: str) -> str:
        # Your vector search logic
        return "Retrieved content..."

kernel.add_plugin(DocumentPlugin(), "Docs")

agent = ChatCompletionAgent(
    kernel=kernel,
    instructions="Use the search_docs function to find information before answering."
)
```

---

## 🎯 QUICK DECISION TREE

```
Need to build with Semantic Kernel?
│
├─ Single agent? → ChatCompletionAgent
│  ├─ Need tools? → Add Plugins
│  └─ Need memory? → Use ChatHistory
│
├─ Multiple agents? → Choose Orchestration
│  ├─ Parallel tasks? → Concurrent
│  ├─ Sequential flow? → Sequential
│  ├─ Dynamic routing? → Handoff
│  └─ Collaboration? → Group Chat
│
└─ Complex workflows? → Magentic Orchestration
```

---

## 📦 IMPORTS REFERENCE

```python
# Core
from semantic_kernel import Kernel
from semantic_kernel.functions import kernel_function, KernelArguments

# Agents
from semantic_kernel.agents import ChatCompletionAgent

# AI Services
from semantic_kernel.connectors.ai.open_ai import (
    AzureChatCompletion,
    AzureChatPromptExecutionSettings,
    OpenAIChatCompletion
)

# Function Calling
from semantic_kernel.connectors.ai import FunctionChoiceBehavior

# Content Types
from semantic_kernel.contents import (
    ChatHistory,
    ChatMessageContent,
    AuthorRole
)

# Orchestration
from semantic_kernel.agents import AgentGroupChat
from semantic_kernel.agents.strategies import (
    KernelFunctionSelectionStrategy,
    DefaultTerminationStrategy
)

# Prompts
from semantic_kernel.functions import KernelFunctionFromPrompt
```

---

## 🚀 BEST PRACTICES

### ✅ DO

- **Use Kernel as Central Hub** - Share services and plugins
- **Descriptive Function Names** - Help LLM understand
- **Type Annotations** - Use `Annotated[Type, "Description"]`
- **Clear Instructions** - Tell agents exactly what to do
- **Error Handling** - Wrap agent calls in try/except
- **Function Filtering** - Limit functions to relevant ones
- **Test Incrementally** - Start simple, add complexity

### ❌ DON'T

- **Don't Share Kernel Across Async** - Create per-request
- **Don't Over-Engineer** - Start simple
- **Don't Skip Descriptions** - LLM needs them
- **Don't Ignore Context Length** - Monitor token usage
- **Don't Mix Sync/Async** - Use async consistently

---

## 🔧 TROUBLESHOOTING

| Issue | Solution |
|-------|----------|
| Functions not called | Check `FunctionChoiceBehavior.Auto()` is set |
| Agent doesn't remember | Use `ChatHistory` or `AgentThread` |
| Import errors | Check package: `pip install semantic-kernel` |
| Service not found | Verify `kernel.add_service()` was called |
| Plugin not working | Check `@kernel_function` decorator |
| Async errors | Ensure using `await` with async functions |

---

## 📊 COMPARISON WITH OTHER FRAMEWORKS

| Feature | Semantic Kernel | Microsoft Agent Framework | AutoGen |
|---------|----------------|---------------------------|---------|
| **Complexity** | Moderate | Simple | High |
| **Best For** | Enterprise production | Quick start | Research |
| **Plugins** | Yes (core feature) | Yes (functions) | Manual |
| **Orchestration** | 5 pre-built patterns | Limited | Custom |
| **Maturity** | Production | Production | Research |

---

## 🎓 LEARNING PATH

```
Level 1: Basics
├─ Kernel creation
├─ Simple agent
└─ Single function

Level 2: Intermediate
├─ Multiple plugins
├─ Function calling
└─ ChatHistory

Level 3: Advanced
├─ Multi-agent orchestration
├─ Custom strategies
└─ Complex workflows

Level 4: Expert
├─ Custom orchestration patterns
├─ Advanced state management
└─ Production optimization
```

---

## 📖 KEY CONCEPTS AT A GLANCE

| Concept | One-Sentence Summary |
|---------|---------------------|
| **Kernel** | Central orchestrator managing services, plugins, and execution |
| **Agent** | Autonomous AI entity that performs tasks and makes decisions |
| **Plugin** | Collection of functions that extend agent capabilities |
| **Function** | Single tool/action an agent can use (@kernel_function) |
| **Orchestration** | Pattern for coordinating multiple agents |
| **ChatHistory** | Message collection for conversation context |
| **Prompt** | Template with variables for dynamic instructions |
| **Execution Settings** | Configuration for model behavior and function calling |

---

## 🌟 WHEN TO USE SEMANTIC KERNEL

### ✅ Perfect For:

- Enterprise production applications
- Plugin-based architecture needs
- Multi-agent orchestration
- Complex workflows with patterns
- Need for stable, supported APIs
- Multi-language requirements (C#, Python, Java)

### ⚠️ Consider Alternatives:

- Quick prototypes → Microsoft Agent Framework
- Research projects → AutoGen
- Simple chatbots → Direct API calls

---

## 📚 RESOURCES

- **Official Docs**: [learn.microsoft.com/semantic-kernel](https://learn.microsoft.com/en-us/semantic-kernel/)
- **Agent Framework**: [learn.microsoft.com/semantic-kernel/frameworks/agent](https://learn.microsoft.com/en-us/semantic-kernel/frameworks/agent/)
- **GitHub**: [github.com/microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel)
- **Examples**: Check `semantic_kernel_example.py` in this repo

---

## 🎯 TL;DR - Ultra Quick Reference

```python
# 1. Create Kernel
kernel = Kernel()
kernel.add_service(AzureChatCompletion())

# 2. Add Plugin
kernel.add_plugin(MyPlugin(), "PluginName")

# 3. Create Agent
agent = ChatCompletionAgent(kernel=kernel, name="Agent", instructions="...")

# 4. Enable Function Calling
settings = AzureChatPromptExecutionSettings()
settings.function_choice_behavior = FunctionChoiceBehavior.Auto()

# 5. Use Agent
response = await agent.invoke("Your question", arguments=KernelArguments(settings=settings))
```

**That's Semantic Kernel in 5 steps!** 🎉

---

*Created from official Microsoft documentation via MCP*  
*Last Updated: October 2024*


