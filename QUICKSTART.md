# Quick Start Guide

## 🚀 Getting Started with Agent Frameworks

This guide will help you get up and running with both Semantic Kernel and AutoGen agent frameworks.

---

## 📋 Prerequisites

- Python 3.8 or higher
- Azure OpenAI account (for Semantic Kernel) or OpenAI account (for AutoGen)
- Basic understanding of async/await in Python

---

## 🔧 Installation

### Step 1: Clone or download this repository

```bash
cd "C:\Ramesh_MCP\Agent Framework"
```

### Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Set up environment variables

Copy `.env.example` to `.env` and fill in your API keys:

```bash
copy .env.example .env
```

Edit `.env` with your credentials:

```env
# For Semantic Kernel
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key-here
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4

# For AutoGen
OPENAI_API_KEY=your-openai-api-key-here
OPENAI_MODEL=gpt-4
```

---

## 🎯 Running the Examples

### Semantic Kernel Examples

Run all Semantic Kernel examples:

```bash
python semantic_kernel_example.py
```

This will demonstrate:
- Basic ChatCompletionAgent creation
- Agent with Kernel
- Agent with Plugins (tools/functions)
- Multi-agent collaboration
- Templated instructions
- Available agent types and orchestration patterns

### AutoGen Examples

Run all AutoGen examples:

```bash
python autogen_example.py
```

This will demonstrate:
- Basic ConversableAgent creation
- User Proxy Agent
- Tool registration and execution
- Multi-agent conversations
- Human-in-the-loop support
- Comparison with Semantic Kernel

### Side-by-Side Comparison

Run the comparison demo:

```bash
python comparison_demo.py
```

This will show:
- Same scenario implemented in both frameworks
- Key differences highlighted
- When to use which framework
- Code comparison

---

## 📚 Understanding the Examples

### Example 1: Basic Agent (Semantic Kernel)

```python
from semantic_kernel.agents import ChatCompletionAgent
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion

agent = ChatCompletionAgent(
    service=AzureChatCompletion(),
    name="HelperAgent",
    instructions="You are a helpful assistant.",
)
```

### Example 2: Basic Agent (AutoGen)

```python
from autogen import ConversableAgent

agent = ConversableAgent(
    name="Assistant",
    system_message="You are a helpful assistant.",
    llm_config={"config_list": [{"model": "gpt-4", "api_key": "..."}]},
)
```

---

## 🎓 Learning Path

### Beginner

1. **Start with README.md** - Understand the frameworks
2. **Run comparison_demo.py** - See the differences
3. **Try semantic_kernel_example.py** - Learn Semantic Kernel basics
4. **Try autogen_example.py** - Learn AutoGen basics

### Intermediate

1. **Modify the examples** - Change instructions, add your own tools
2. **Create a simple agent** - Build a weather bot or calculator
3. **Experiment with plugins** - Add custom functionality
4. **Try multi-agent setups** - Make agents collaborate

### Advanced

1. **Build production agents** - Use Semantic Kernel for real apps
2. **Experiment with patterns** - Try AutoGen's cutting-edge features
3. **Implement orchestration** - Use Group Chat, Magentic patterns
4. **Add monitoring** - Integrate MLflow for tracing

---

## 🔑 Key Concepts

### Semantic Kernel

- **Kernel**: Central orchestrator for services and plugins
- **Plugins**: Reusable functionality (@kernel_function)
- **ChatCompletionAgent**: Basic agent type
- **AgentThread**: Conversation state management
- **Orchestration**: Pre-built patterns (Concurrent, Sequential, etc.)

### AutoGen

- **ConversableAgent**: Core agent abstraction
- **User Proxy**: Agent that executes tools
- **Tool Registration**: register_for_llm() / register_for_execution()
- **initiate_chat()**: Start agent conversations
- **Human-in-the-Loop**: ALWAYS, NEVER, TERMINATE modes

---

## 🐛 Troubleshooting

### Issue: "Module not found"

**Solution**: Make sure you installed dependencies:
```bash
pip install -r requirements.txt
```

### Issue: "API key not found"

**Solution**: Check your `.env` file and ensure variables are set correctly.

### Issue: "Connection error"

**Solution**: Verify your Azure OpenAI endpoint and API key are correct.

### Issue: "Import error for semantic_kernel"

**Solution**: Ensure you have the latest version:
```bash
pip install --upgrade semantic-kernel
```

---

## 📖 Next Steps

1. **Read the official documentation**:
   - [Semantic Kernel Docs](https://learn.microsoft.com/en-us/semantic-kernel/)
   - [AutoGen Docs](https://microsoft.github.io/autogen/)

2. **Explore more examples**:
   - Check Microsoft's GitHub repositories
   - Look at community examples

3. **Build your own agent**:
   - Start with a simple use case
   - Add complexity gradually
   - Test thoroughly before production

4. **Join the community**:
   - GitHub Discussions
   - Stack Overflow
   - Microsoft Tech Community

---

## 💡 Tips

- **Start simple**: Begin with basic agents before adding complexity
- **Use Semantic Kernel for production**: It's stable and supported
- **Use AutoGen for experimentation**: Try new patterns and ideas
- **Test thoroughly**: Agents can behave unpredictably
- **Monitor and trace**: Use MLflow or Application Insights
- **Iterate**: Agent development is an iterative process

---

## 🎯 Common Use Cases

### Semantic Kernel
- Customer service chatbots
- Enterprise automation
- Document processing
- Data analysis assistants
- Production AI applications

### AutoGen
- Research prototypes
- Multi-agent simulations
- Complex task decomposition
- Experimental workflows
- Pattern exploration

---

## 📞 Support

If you encounter issues:

1. Check the troubleshooting section above
2. Review the official documentation
3. Search GitHub issues
4. Ask in community forums
5. Contact Microsoft support (for enterprise)

---

## ✅ Checklist

Before you start:
- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Environment variables configured (`.env` file)
- [ ] API keys obtained (Azure OpenAI or OpenAI)
- [ ] Examples reviewed (README.md)

Ready to build agents!

---

## 🎉 Success!

If you've made it this far, you're ready to build AI agents! Start with the examples, experiment, and build something amazing.

Happy coding! 🚀


