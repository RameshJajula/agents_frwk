# Agent Framework Cheatsheet

Quick reference for Microsoft Agent Framework (2024).

## Table of Contents
- [Core Concepts](#core-concepts)
- [Agents](#agents)
- [Workflows](#workflows)
- [Common Patterns](#common-patterns)

---

## Core Concepts

### What is Agent Framework?

**Microsoft's NEWEST and SIMPLEST AI framework (2024)**

```
Agent Framework = Agents + Workflows

✓ Simplest code of all frameworks
✓ Built-in workflow orchestration (unique!)
✓ Type-safe and modern
✓ Production-ready from day 1
```

### Two Main Capabilities

1. **Agents** - Simple AI conversations with tools
2. **Workflows** - Complex orchestration (sequential, parallel, conditional)

---

## Agents

### Create Basic Agent

```python
import asyncio
from agent_framework.azure import AzureOpenAIChatClient
from azure.identity.aio import AzureCliCredential

async def main():
    async with AzureCliCredential() as credential:
        agent = AzureOpenAIChatClient(
            endpoint="https://your-resource.openai.azure.com/",
            credential=credential,
            ai_model_id="gpt-4o-mini"
        ).create_agent(
            name="MyAgent",
            instructions="You are a helpful assistant"
        )
        
        # Run agent
        result = await agent.run("Hello!")
        print(result.text)

asyncio.run(main())
```

### Agent with Azure AI

```python
from agent_framework.azure import AzureAIAgentClient

async with AzureCliCredential() as credential:
    agent = AzureAIAgentClient(
        async_credential=credential
    ).create_agent(
        instructions="You are helpful"
    )
```

### Streaming Responses

```python
# Real-time streaming
async for chunk in agent.run_stream("Write a story"):
    if chunk.text:
        print(chunk.text, end="", flush=True)
```

### Adding Function Tools

```python
from typing import Annotated
from pydantic import Field

def get_weather(
    city: Annotated[str, Field(description="City name")]
) -> str:
    """Get weather for a city."""
    return f"Weather in {city}: 22°C"

agent = chat_client.create_agent(
    instructions="You are a weather assistant",
    tools=get_weather  # Single tool
    # or
    tools=[tool1, tool2, tool3]  # Multiple tools
)
```

### Multi-turn Conversations

```python
# Create thread
thread = agent.get_new_thread()

# Conversation with memory
result1 = await agent.run("My name is Alice", thread=thread)
result2 = await agent.run("What's my name?", thread=thread)
# Agent remembers: "Alice"
```

### Structured Output

```python
from pydantic import BaseModel

class PersonInfo(BaseModel):
    name: str
    age: int
    occupation: str

# Agent returns structured JSON
# (Check latest API for response_format parameter)
```

---

## Workflows

### Core Components

```
WORKFLOW = Executors + Edges

Executors: Processing nodes (AI agents or custom code)
Edges: Connections between executors
Workflow: The complete graph
```

### Simple Sequential Workflow

```python
from agent_framework import executor, WorkflowBuilder, WorkflowContext

@executor
async def step1(text: str, ctx: WorkflowContext[str]):
    result = text.upper()
    await ctx.send_message(result)

@executor
async def step2(text: str, ctx: WorkflowContext[None, str]):
    result = text[::-1]
    await ctx.yield_output(result)

workflow = (
    WorkflowBuilder()
    .set_start_executor(step1)
    .add_edge(step1, step2)
    .build()
)

# Run
async for event in workflow.run_stream("hello"):
    print(event)
```

### Executor Patterns

#### Decorator Pattern (Simple)
```python
@executor(id="my_executor")
async def my_step(input: str, ctx: WorkflowContext[str]):
    result = process(input)
    await ctx.send_message(result)
```

#### Class Pattern (Advanced)
```python
from agent_framework import Executor, handler

class MyExecutor(Executor):
    def __init__(self, config: str):
        super().__init__(id="my_executor")
        self.config = config
    
    @handler
    async def process(self, input: str, ctx: WorkflowContext[str]):
        result = f"{input} - {self.config}"
        await ctx.send_message(result)
```

### Edge Types

#### Direct Edge
```python
# A always goes to B
.add_edge(executor_a, executor_b)
```

#### Conditional Edge
```python
# A goes to B only if condition met
.add_edge(
    executor_a,
    executor_b,
    condition=lambda result: result.is_valid
)
```

#### Fan-Out (One to Many)
```python
# Distribute to multiple executors
.add_fan_out_edges(
    source_executor,
    [target1, target2, target3]
)
```

#### Fan-In (Many to One)
```python
# Aggregate from multiple sources
.add_fan_in_edges(
    [source1, source2, source3],
    aggregator_executor
)
```

#### Switch-Case
```python
.add_switch(
    router_executor,
    lambda switch: (
        switch
        .add_case(lambda msg: msg.type == "A", handler_a)
        .add_case(lambda msg: msg.type == "B", handler_b)
        .set_default(default_handler)
    )
)
```

### WorkflowContext Methods

```python
# Send to next executor
await ctx.send_message(data)

# Produce final output
await ctx.yield_output(result)

# Executor private state
state = await ctx.get_state()
await ctx.set_state({"key": "value"})

# Shared state (all executors)
value = await ctx.get_shared_state("key")
await ctx.set_shared_state("key", value)

# Custom events
await ctx.add_event(MyEvent(...))
```

### Agents in Workflows

```python
from agent_framework.azure import AzureOpenAIChatClient

# Create AI agents
agent1 = chat_client.create_agent(
    instructions="You are a researcher"
)

agent2 = chat_client.create_agent(
    instructions="You are a writer"
)

# Mix with custom executors
@executor
async def process(data: str, ctx: WorkflowContext[str]):
    await ctx.send_message(data)

# Build workflow
workflow = (
    WorkflowBuilder()
    .set_start_executor(agent1)      # AI
    .add_edge(agent1, process)       # AI → Code
    .add_edge(process, agent2)       # Code → AI
    .build()
)
```

### Concurrent Pattern

```python
# Parallel processing
workflow = (
    WorkflowBuilder()
    .set_start_executor(dispatcher)
    .add_fan_out_edges(dispatcher, [worker1, worker2, worker3])  # Parallel
    .add_fan_in_edges([worker1, worker2, worker3], aggregator)   # Combine
    .build()
)
```

### Event Monitoring

```python
from agent_framework import (
    ExecutorInvokeEvent,
    ExecutorCompleteEvent,
    WorkflowOutputEvent,
    WorkflowErrorEvent
)

async for event in workflow.run_stream(input):
    match event:
        case ExecutorInvokeEvent():
            print(f"Starting: {event.executor_id}")
        case ExecutorCompleteEvent():
            print(f"Done: {event.executor_id}")
        case WorkflowOutputEvent():
            print(f"Result: {event.data}")
        case WorkflowErrorEvent():
            print(f"Error: {event.exception}")
```

### Checkpointing

```python
# Enable checkpointing
workflow = (
    WorkflowBuilder()
    ...
    .enable_checkpointing()
    .build()
)

# Run with checkpoint storage
async for event in workflow.run_stream(
    input_data,
    checkpoint_storage=my_storage
):
    pass

# Resume from checkpoint
async for event in workflow.run_stream_from_checkpoint(
    checkpoint_id,
    checkpoint_storage=my_storage
):
    pass
```

---

## Common Patterns

### Simple Chatbot (Agent)

```python
agent = chat_client.create_agent(
    instructions="You are helpful"
)
result = await agent.run("Hello")
```

### Chatbot with Tools (Agent)

```python
def my_tool(param: str) -> str:
    return f"Result: {param}"

agent = chat_client.create_agent(
    instructions="You are helpful",
    tools=my_tool
)
```

### Sequential Process (Workflow)

```python
workflow = (
    WorkflowBuilder()
    .set_start_executor(step1)
    .add_edge(step1, step2)
    .add_edge(step2, step3)
    .build()
)
```

### Parallel Processing (Workflow)

```python
workflow = (
    WorkflowBuilder()
    .set_start_executor(dispatcher)
    .add_fan_out_edges(dispatcher, [worker1, worker2])
    .add_fan_in_edges([worker1, worker2], aggregator)
    .build()
)
```

### Multi-Agent Workflow

```python
workflow = (
    WorkflowBuilder()
    .set_start_executor(researcher_agent)
    .add_edge(researcher_agent, writer_agent)
    .add_edge(writer_agent, reviewer_agent)
    .build()
)
```

---

## Environment Variables

```bash
# Azure OpenAI
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
set AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o-mini

# Azure AI
set AZURE_AI_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project
set AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-4o-mini
```

---

## Quick Start Template

```python
import asyncio
from agent_framework.azure import AzureOpenAIChatClient
from azure.identity.aio import AzureCliCredential

async def main():
    async with AzureCliCredential() as credential:
        # Create agent
        agent = AzureOpenAIChatClient(
            credential=credential
        ).create_agent(
            instructions="You are helpful"
        )
        
        # Use agent
        result = await agent.run("Hello!")
        print(result.text)

asyncio.run(main())
```

---

## Agent Framework vs Others

| Feature | Agent Framework | Semantic Kernel | AutoGen |
|---------|----------------|-----------------|---------|
| Simplicity | ⭐⭐⭐ Best | ⭐⭐ Good | ⭐⭐ Good |
| Workflows | ⭐⭐⭐ Only one! | ❌ No | ❌ No |
| Agents | ⭐⭐⭐ Simple | ⭐⭐⭐ Advanced | ⭐⭐⭐ Flexible |
| Production | ⭐⭐⭐ Ready | ⭐⭐⭐ Best | ⭐⭐ OK |
| Innovation | ⭐⭐ Modern | ⭐⭐ Stable | ⭐⭐⭐ Cutting-edge |

---

## Resources

- **Official Docs:** https://learn.microsoft.com/agent-framework/
- **Tutorials:** See `AgentFramework/` folder (12 lessons!)
- **Comparison:** `THREE_FRAMEWORKS_COMPARISON.md`
- **Decision Guide:** `WHEN_TO_USE_WHAT_SIMPLE_GUIDE.md`

---

*Microsoft Agent Framework - The modern, unified approach to AI agents and workflows!* 🚀

