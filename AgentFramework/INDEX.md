# Agent Framework Folder - Complete Learning Path

## 📚 What's in This Folder?

This folder contains **hands-on code examples** for learning Microsoft Agent Framework, organized from beginner to expert level.

**Microsoft Agent Framework** is the NEWEST and SIMPLEST agent framework from Microsoft (2024). It covers TWO main capabilities:

1. **Agents** - Simple ChatAgents for AI conversations
2. **Workflows** - Complex orchestration of executors and agents

## 🎯 Learning Path

## 📖 Complete Curriculum: 19 Comprehensive Lessons!

### 📘 Part 1: Agents (Level 1-2) - 6 Lessons

#### Level 1: Agent Basics

**`01_basic_chatagent.py`** - The Foundation
- ✅ What is a ChatAgent?
- ✅ Creating your first agent
- ✅ Chat clients (Azure OpenAI, Azure AI)
- ✅ Agent configuration
- **Time: 10 minutes | Difficulty: ⭐**

**`02_running_agent.py`** - Running Agents
- ✅ Running agents (run vs run_stream)
- ✅ Sync and streaming responses
- ✅ AgentThread basics
- ✅ Response handling
- **Time: 15 minutes | Difficulty: ⭐**

**`03_function_tools.py`** - Adding Tools
- ✅ What are function tools?
- ✅ Defining Python functions as tools
- ✅ Type annotations and descriptions
- ✅ Agent tool calling
- **Time: 20 minutes | Difficulty: ⭐⭐**

#### Level 2: Intermediate Agent Features

**`04_multi_turn_conversation.py`** - Conversation Threads
- ✅ AgentThread management
- ✅ Multi-turn conversations
- ✅ Thread serialization and persistence
- ✅ Multiple independent conversations
- **Time: 25 minutes | Difficulty: ⭐⭐**

**`05_streaming_responses.py`** - Real-time Streaming
- ✅ Streaming vs non-streaming
- ✅ run_stream() method
- ✅ Processing chunks
- ✅ Real-time user experience
- **Time: 20 minutes | Difficulty: ⭐⭐**

**`06_structured_output.py`** - JSON Output
- ✅ Structured output from agents
- ✅ JSON schema generation
- ✅ Pydantic models
- ✅ Type-safe responses
- **Time: 25 minutes | Difficulty: ⭐⭐⭐**

### 📙 Part 2: Workflows (Level 3-4) - 6 Lessons

#### Level 3: Workflow Basics

**`07_workflow_basics.py`** - Introduction to Workflows
- ✅ What are workflows?
- ✅ Executors and edges
- ✅ Sequential workflows
- ✅ WorkflowBuilder
- **Time: 30 minutes | Difficulty: ⭐⭐⭐**

**`08_workflow_executors.py`** - Creating Executors
- ✅ Executor class
- ✅ @executor decorator
- ✅ @handler decorator
- ✅ WorkflowContext
- **Time: 35 minutes | Difficulty: ⭐⭐⭐**

**`09_workflow_edges.py`** - Connecting Executors
- ✅ Direct edges
- ✅ Conditional edges
- ✅ Fan-out and fan-in
- ✅ Switch-case patterns
- **Time: 40 minutes | Difficulty: ⭐⭐⭐⭐**

#### Level 4: Advanced Workflows

**`10_concurrent_workflows.py`** - Parallel Processing
- ✅ Concurrent execution
- ✅ Fan-out patterns
- ✅ Aggregation patterns
- ✅ Performance optimization
- **Time: 45 minutes | Difficulty: ⭐⭐⭐⭐**

**`11_agents_in_workflows.py`** - Agents as Executors
- ✅ AgentExecutor
- ✅ Mixing agents and custom executors
- ✅ Multi-agent workflows
- ✅ Agent collaboration
- **Time: 50 minutes | Difficulty: ⭐⭐⭐⭐**

**`12_production_workflows.py`** - Production Patterns
- ✅ Checkpointing and resumption
- ✅ Shared state management
- ✅ Error handling
- ✅ Event streaming
- ✅ Best practices
- **Time: 60 minutes | Difficulty: ⭐⭐⭐⭐⭐**

### 📕 Part 3: BONUS Advanced Features (Level 5) - 7 Lessons 🌟

**`13_human_approvals.py`** - Function Approvals
- ✅ approval_mode="always_require"
- ✅ Human-in-the-loop for functions
- ✅ Approval request handling
- ✅ Safety and governance
- **Time: 30 minutes | Difficulty: ⭐⭐⭐⭐**

**`14_agent_as_tool.py`** - Nested Agents
- ✅ Agents as tools for other agents
- ✅ agent.as_tool() method
- ✅ Agent composition patterns
- ✅ Specialist delegation
- **Time: 35 minutes | Difficulty: ⭐⭐⭐⭐**

**`15_code_interpreter.py`** - Code Execution
- ✅ HostedCodeInterpreterTool
- ✅ Python code execution
- ✅ Data analysis and visualization
- ✅ Sandboxed safety
- **Time: 40 minutes | Difficulty: ⭐⭐⭐⭐**

**`16_telemetry_observability.py`** - Monitoring
- ✅ OpenTelemetry integration
- ✅ setup_observability()
- ✅ Azure Monitor integration
- ✅ Production monitoring
- **Time: 35 minutes | Difficulty: ⭐⭐⭐⭐**

**`17_orchestration_patterns.py`** - Pre-built Patterns
- ✅ SequentialBuilder
- ✅ ConcurrentBuilder
- ✅ HandoffBuilder
- ✅ MagenticBuilder (Magentic-One!)
- **Time: 50 minutes | Difficulty: ⭐⭐⭐⭐⭐**

**`18_workflow_request_response.py`** - External Integration
- ✅ RequestInfoExecutor
- ✅ External API integration
- ✅ Human-in-loop for workflows
- ✅ Pausable workflows
- **Time: 45 minutes | Difficulty: ⭐⭐⭐⭐⭐**

**`19_complete_use_cases.py`** - Real-World Examples
- ✅ Customer service system
- ✅ Document processing
- ✅ Content creation platform
- ✅ Data analysis pipeline
- ✅ Feature selection guide
- **Time: 60 minutes | Difficulty: ⭐⭐⭐⭐⭐**

## 🚀 How to Use This Folder

### Step 1: Core Agents (Level 1-2) - Essential
```bash
python 01_basic_chatagent.py
python 02_running_agent.py
python 03_function_tools.py
python 04_multi_turn_conversation.py
python 05_streaming_responses.py
python 06_structured_output.py
```

### Step 2: Core Workflows (Level 3-4) - Essential
```bash
python 07_workflow_basics.py
python 08_workflow_executors.py
python 09_workflow_edges.py
python 10_concurrent_workflows.py
python 11_agents_in_workflows.py
python 12_production_workflows.py
```

### Step 3: Bonus Advanced Features (Level 5) - Optional but Powerful!
```bash
python 13_human_approvals.py         # Function approvals
python 14_agent_as_tool.py           # Nested agents
python 15_code_interpreter.py        # Code execution
python 16_telemetry_observability.py # Monitoring
python 17_orchestration_patterns.py  # Pre-built patterns
python 18_workflow_request_response.py # External integration
python 19_complete_use_cases.py      # Real-world examples
```

### Step 3: Read the Code
- Each file is **heavily commented**
- Explanations are inline
- Learn by reading AND running

### Step 4: Experiment
- Modify the code
- Try different configurations
- Build your own agents and workflows

## 📊 Progress Tracker

### Part 1: Agents (Essential)
- [ ] 01_basic_chatagent.py
- [ ] 02_running_agent.py
- [ ] 03_function_tools.py
- [ ] 04_multi_turn_conversation.py
- [ ] 05_streaming_responses.py
- [ ] 06_structured_output.py

### Part 2: Workflows (Essential)
- [ ] 07_workflow_basics.py
- [ ] 08_workflow_executors.py
- [ ] 09_workflow_edges.py
- [ ] 10_concurrent_workflows.py
- [ ] 11_agents_in_workflows.py
- [ ] 12_production_workflows.py

### Part 3: Bonus Advanced (Optional)
- [ ] 13_human_approvals.py
- [ ] 14_agent_as_tool.py
- [ ] 15_code_interpreter.py
- [ ] 16_telemetry_observability.py
- [ ] 17_orchestration_patterns.py
- [ ] 18_workflow_request_response.py
- [ ] 19_complete_use_cases.py

## 🎓 Learning Tips

### For Beginners
1. **Start with Agents** - Workflows build on agent knowledge
2. **Don't rush** - Take time with each example
3. **Type the code** - Don't just copy-paste
4. **Run examples** - See it in action
5. **Experiment** - Change things and observe

### For Intermediate Learners
1. **Understand the difference** - Agents vs Workflows
2. **Build small projects** - Apply what you learn
3. **Combine concepts** - Mix agents with workflows
4. **Read documentation** - Dive deeper

### For Advanced Learners
1. **Master workflows** - This is where power lies
2. **Optimize** - Make workflows efficient
3. **Build complex systems** - Multi-agent orchestration
4. **Contribute** - Share your patterns

## 🔧 Setup Requirements

### Environment Variables

```bash
# Option 1: Azure OpenAI
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
set AZURE_OPENAI_API_KEY=your-api-key
set AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o-mini

# Option 2: Azure AI
set AZURE_AI_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project
set AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-4o-mini
```

### Install Dependencies

```bash
# For agents
pip install agent-framework

# For workflows (includes agents)
pip install agent-framework-core
```

## 📖 Additional Resources

- **Official Docs**: https://learn.microsoft.com/agent-framework/
- **Comparison**: `../THREE_FRAMEWORKS_COMPARISON.md`
- **Full Example**: `../microsoft_agent_framework_example.py`
- **Cheatsheet**: `AGENT_FRAMEWORK_CHEATSHEET.md`

## 💡 What You'll Build

### After Completing Agents (Level 1-2)
- ✅ Create ChatAgents
- ✅ Add function tools to agents
- ✅ Manage multi-turn conversations
- ✅ Stream responses in real-time
- ✅ Get structured JSON output

### After Completing Workflows (Level 3-4)
- ✅ Build sequential workflows
- ✅ Create custom executors
- ✅ Implement conditional logic
- ✅ Run concurrent processes
- ✅ Orchestrate multi-agent systems
- ✅ Build production-ready workflows

## 🎯 Quick Start Pattern

### Simple Agent
```python
from agent_framework.azure import AzureOpenAIChatClient
from azure.identity import AzureCliCredential

# Create agent
agent = AzureOpenAIChatClient(
    credential=AzureCliCredential()
).create_agent(
    instructions="You are a helpful assistant"
)

# Run agent
result = await agent.run("Hello!")
print(result.text)
```

### Simple Workflow
```python
from agent_framework import executor, WorkflowBuilder, WorkflowContext

# Define executors
@executor
async def step1(text: str, ctx: WorkflowContext[str]):
    await ctx.send_message(text.upper())

@executor
async def step2(text: str, ctx: WorkflowContext[None, str]):
    await ctx.yield_output(text[::-1])

# Build workflow
workflow = (
    WorkflowBuilder()
    .set_start_executor(step1)
    .add_edge(step1, step2)
    .build()
)

# Run workflow
async for event in workflow.run_stream("hello"):
    print(event)
```

## 🤔 Need Help?

1. **Read the code comments** - They're detailed!
2. **Check the cheatsheet** - Quick reference
3. **Review official docs** - Deep dive
4. **Experiment** - Learn by doing

## 🌟 Why Agent Framework?

### Simplest Framework
- **Least code** - Get started in minutes
- **Clean API** - Easy to understand
- **Modern** - Latest Microsoft technology

### Most Powerful
- **Agents** - Simple AI conversations
- **Workflows** - Complex orchestration
- **Both together** - Ultimate flexibility

### Production Ready
- **Built-in streaming** - Real-time UX
- **Type-safe** - Catch errors early
- **Checkpointing** - Resume long workflows
- **Azure integration** - Enterprise ready

## ✨ Ready?

**Start with: `01_basic_chatagent.py`**

Good luck on your Agent Framework journey! 🚀

---

*Created for hands-on learning*  
*Progress at your own pace*  
*Have fun building!*

