# AutoGen Cheatsheet

Quick reference for AutoGen framework concepts and patterns.

## Table of Contents
- [Core Concepts](#core-concepts)
- [ConversableAgent](#conversableagent)
- [Tool/Function Calling](#toolfunction-calling)
- [Human Input Modes](#human-input-modes)
- [Multi-Agent Patterns](#multi-agent-patterns)
- [Common Patterns](#common-patterns)

---

## Core Concepts

### ConversableAgent
The fundamental building block in AutoGen. Can chat with LLMs, humans, other agents, and execute tools.

```python
from autogen import ConversableAgent

agent = ConversableAgent(
    name="AgentName",
    system_message="Your role/instructions",
    llm_config={"config_list": [...]} or False,
    human_input_mode="NEVER" | "ALWAYS" | "TERMINATE",
    max_consecutive_auto_reply=10,
    is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", ""),
)
```

### Key Parameters

| Parameter | Description | Options |
|-----------|-------------|---------|
| `name` | Agent identifier | Any string |
| `system_message` | Agent's instructions/personality | String |
| `llm_config` | LLM configuration | Dict or `False` |
| `human_input_mode` | When to ask humans | `"NEVER"`, `"ALWAYS"`, `"TERMINATE"` |
| `max_consecutive_auto_reply` | Max auto-replies | Integer (default: ∞) |
| `is_termination_msg` | When to stop | Lambda function |

---

## ConversableAgent

### Create Basic Agent

```python
# With LLM
config_list = [{
    "model": "gpt-4o-mini",
    "api_key": "your-api-key",
}]

assistant = ConversableAgent(
    name="Assistant",
    system_message="You are a helpful assistant.",
    llm_config={"config_list": config_list}
)

# Without LLM (User Proxy)
user_proxy = ConversableAgent(
    name="UserProxy",
    llm_config=False,
    human_input_mode="NEVER"
)
```

### LLM Configuration

```python
# Basic
config_list = [{
    "model": "gpt-4o-mini",
    "api_key": "your-key",
}]

# Advanced
config_list = [{
    "model": "gpt-4o-mini",
    "api_key": "your-key",
    "temperature": 0.7,
    "max_tokens": 1000,
    "top_p": 0.9,
}]

# Fallback (tries multiple models)
config_list = [
    {"model": "gpt-4o", "api_key": "..."},
    {"model": "gpt-4o-mini", "api_key": "..."},  # Fallback
]
```

### Starting Conversations

```python
# Agent 1 initiates chat with Agent 2
user_proxy.initiate_chat(
    assistant,
    message="Your task or question here"
)
```

---

## Tool/Function Calling

### The Two-Agent Pattern

```
┌─────────────┐             ┌──────────────┐
│  Assistant  │ "Use tool"  │  User Proxy  │
│  (suggest)  │ ─────────→  │  (execute)   │
└─────────────┘             └──────────────┘
```

### Defining a Tool

```python
from typing import Annotated, Literal

def calculator(
    a: Annotated[int, "First number"],
    b: Annotated[int, "Second number"],
    operator: Annotated[Literal["+", "-", "*", "/"], "Operation"]
) -> int:
    """Perform basic arithmetic."""
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        return int(a / b)
```

### Registering Tools

```python
# Step 1: Register with Assistant (so it can suggest)
assistant.register_for_llm(
    name="calculator",
    description="A simple calculator for arithmetic"
)(calculator)

# Step 2: Register with User Proxy (so it can execute)
user_proxy.register_for_execution(
    name="calculator"
)(calculator)
```

### Multiple Tools

```python
# Define tools
def add(a: int, b: int) -> int:
    return a + b

def multiply(a: int, b: int) -> int:
    return a * b

# Register all tools
tools = [
    ("add", "Add two numbers", add),
    ("multiply", "Multiply two numbers", multiply),
]

for name, desc, func in tools:
    assistant.register_for_llm(name=name, description=desc)(func)
    user_proxy.register_for_execution(name=name)(func)
```

---

## Human Input Modes

### NEVER (Fully Automated)
```python
agent = ConversableAgent(
    name="AutoAgent",
    llm_config=False,
    human_input_mode="NEVER"  # Never asks for input
)
```
**Use when:** Fully automated, low-risk tasks

### ALWAYS (Interactive)
```python
agent = ConversableAgent(
    name="InteractiveAgent",
    llm_config=False,
    human_input_mode="ALWAYS"  # Asks after EVERY message
)
```
**Use when:** Debugging, learning, high-stakes decisions

### TERMINATE (Approval Workflow)
```python
agent = ConversableAgent(
    name="ApprovalAgent",
    llm_config=False,
    human_input_mode="TERMINATE",  # Asks when ready to end
    is_termination_msg=lambda msg: "DONE" in msg.get("content", "")
)
```
**Use when:** Need approval before completing

---

## Multi-Agent Patterns

### Writer-Reviewer Pattern

```python
writer = ConversableAgent(
    name="Writer",
    system_message="Write content. End with 'DONE'.",
    llm_config={"config_list": config_list}
)

reviewer = ConversableAgent(
    name="Reviewer",
    system_message="Review content. Say 'APPROVED' or provide feedback.",
    llm_config={"config_list": config_list},
    is_termination_msg=lambda msg: "APPROVED" in msg.get("content", "")
)

# Reviewer asks Writer
reviewer.initiate_chat(writer, message="Write a summary of AI")
```

### Specialized Experts

```python
python_expert = ConversableAgent(
    name="PythonExpert",
    system_message="You are a Python expert. Provide Python advice.",
    llm_config={"config_list": config_list}
)

sql_expert = ConversableAgent(
    name="SQLExpert",
    system_message="You are a SQL expert. Provide SQL advice.",
    llm_config={"config_list": config_list}
)

coordinator = ConversableAgent(
    name="Coordinator",
    system_message="Route questions to experts.",
    llm_config={"config_list": config_list}
)
```

---

## Common Patterns

### Termination Conditions

```python
# Keyword-based
is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", "")

# Case-insensitive
is_termination_msg=lambda msg: "terminate" in msg.get("content", "").lower()

# Multiple keywords
is_termination_msg=lambda msg: any(
    word in msg.get("content", "").upper()
    for word in ["TERMINATE", "DONE", "COMPLETE"]
)

# Empty content
is_termination_msg=lambda msg: not msg.get("content")
```

### Conversation Control

```python
agent = ConversableAgent(
    name="ControlledAgent",
    llm_config={"config_list": config_list},
    max_consecutive_auto_reply=10,  # Max 10 auto-replies
    is_termination_msg=lambda msg: "DONE" in msg.get("content", ""),
)
```

### Helper Function for Tool Registration

```python
def register_tools(assistant, user_proxy, tools):
    """
    Register multiple tools with both agents.
    
    Args:
        assistant: Assistant agent
        user_proxy: User proxy agent
        tools: List of (name, description, function) tuples
    """
    for name, description, func in tools:
        assistant.register_for_llm(name=name, description=description)(func)
        user_proxy.register_for_execution(name=name)(func)
```

---

## Quick Start Template

```python
import os
from autogen import ConversableAgent

# 1. Configure LLM
config_list = [{
    "model": "gpt-4o-mini",
    "api_key": os.getenv("OPENAI_API_KEY"),
}]

# 2. Create Assistant
assistant = ConversableAgent(
    name="Assistant",
    system_message="You are a helpful assistant.",
    llm_config={"config_list": config_list},
    human_input_mode="NEVER",
)

# 3. Create User Proxy
user_proxy = ConversableAgent(
    name="User",
    llm_config=False,
    human_input_mode="NEVER",
    is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", ""),
    max_consecutive_auto_reply=10,
)

# 4. (Optional) Define and register tools
def my_tool(param: str) -> str:
    return f"Processed: {param}"

assistant.register_for_llm(name="my_tool", description="...")(my_tool)
user_proxy.register_for_execution(name="my_tool")(my_tool)

# 5. Start conversation
user_proxy.initiate_chat(
    assistant,
    message="Your task here"
)
```

---

## Best Practices

### ✅ DO
- Use clear, descriptive agent names
- Write detailed system messages
- Add type hints to all tool functions
- Use `Annotated` for parameter descriptions
- Set `max_consecutive_auto_reply` as safety
- Log conversations for debugging
- Start with restrictive settings, relax later

### ❌ DON'T
- Create agents without clear roles
- Skip type hints on tool functions
- Forget termination conditions
- Use vague system messages
- Ignore cost implications
- Skip testing individual agents

---

## Environment Variables

```bash
# Windows
set OPENAI_API_KEY=your-api-key
set OPENAI_MODEL=gpt-4o-mini

# Linux/Mac
export OPENAI_API_KEY=your-api-key
export OPENAI_MODEL=gpt-4o-mini
```

---

## Resources

- **Official Docs:** https://microsoft.github.io/autogen/
- **Tutorials:** See `AutoGen/` folder
- **Comparison:** `THREE_FRAMEWORKS_COMPARISON.md`

---

## AutoGen vs Semantic Kernel

| Feature | AutoGen | Semantic Kernel |
|---------|---------|-----------------|
| Core Concept | ConversableAgent | Kernel + Agents |
| Tool Pattern | `register_for_llm()` + `register_for_execution()` | `@kernel_function` decorator |
| Multi-Agent | `initiate_chat()`, `GroupChat` | `AgentGroupChat` |
| Maturity | Research/Experimental | Production-ready |
| Flexibility | Very flexible | More structured |
| Use Case | Rapid prototyping | Enterprise applications |

---

*Last updated: 2025*

