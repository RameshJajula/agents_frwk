# Kernel Folder - Complete Learning Path

## 📚 What's in This Folder?

This folder contains **hands-on code examples** for learning Semantic Kernel, organized from beginner to expert level.

## 🎯 Learning Path

### 📘 Level 1: Basics (Start Here!)

#### `01_basic_kernel.py` - The Foundation
- ✅ What is a Kernel?
- ✅ Creating your first Kernel
- ✅ Adding AI services
- ✅ Understanding the Kernel's role
- **Time: 10 minutes**
- **Difficulty: ⭐**

#### `02_basic_agent.py` - Your First Agent
- ✅ What is an Agent?
- ✅ Creating a ChatCompletionAgent
- ✅ Writing instructions
- ✅ Getting responses
- **Time: 15 minutes**
- **Difficulty: ⭐**

#### `03_single_function.py` - Adding Tools
- ✅ What is a Plugin?
- ✅ The @kernel_function decorator
- ✅ Creating your first function
- ✅ Enabling function calling
- **Time: 20 minutes**
- **Difficulty: ⭐⭐**

### 📗 Level 2: Intermediate

#### `04_multiple_plugins.py` - Scaling Up
- ✅ Multiple plugins with multiple functions
- ✅ How agents choose functions
- ✅ Plugin organization best practices
- ✅ Working with 3+ plugins
- **Time: 25 minutes**
- **Difficulty: ⭐⭐**

#### `05_function_calling.py` - Advanced Control
- ✅ FunctionChoiceBehavior strategies
- ✅ Auto vs Required vs None
- ✅ Filtering functions
- ✅ Controlling execution
- **Time: 30 minutes**
- **Difficulty: ⭐⭐⭐**

#### `06_chat_history.py` - Memory Management
- ✅ What is ChatHistory?
- ✅ Multi-turn conversations
- ✅ Message types (System/User/Assistant)
- ✅ Context management
- **Time: 20 minutes**
- **Difficulty: ⭐⭐**

### 📙 Level 3: Advanced (Coming Soon)

#### `07_multi_agent_orchestration.py` - Agent Collaboration
- Multi-agent patterns
- Agent communication
- Orchestration strategies
- **Difficulty: ⭐⭐⭐**

#### `08_custom_strategies.py` - Advanced Orchestration
- Custom selection strategies
- Termination strategies
- Agent coordination
- **Difficulty: ⭐⭐⭐⭐**

#### `09_complex_workflows.py` - Real-World Patterns
- Sequential workflows
- Concurrent execution
- Handoff patterns
- **Difficulty: ⭐⭐⭐⭐**

### 📕 Level 4: Expert (Coming Soon)

#### `10_custom_orchestration.py` - Build Your Own
- Creating custom patterns
- Advanced coordination
- Production patterns
- **Difficulty: ⭐⭐⭐⭐⭐**

#### `11_state_management.py` - Advanced State
- AgentThread usage
- State persistence
- Multi-conversation handling
- **Difficulty: ⭐⭐⭐⭐⭐**

#### `12_production_optimization.py` - Production Ready
- Performance optimization
- Error handling
- Monitoring & logging
- Best practices
- **Difficulty: ⭐⭐⭐⭐⭐**

## 🚀 How to Use This Folder

### Step 1: Start from the Beginning
```bash
# Run the first example
python 01_basic_kernel.py

# Then progress sequentially
python 02_basic_agent.py
python 03_single_function.py
# ... and so on
```

### Step 2: Read the Code
- Each file is **heavily commented**
- Explanations are inline
- Learn by reading AND running

### Step 3: Experiment
- Modify the code
- Try different values
- Break things and fix them
- That's how you learn!

### Step 4: Progress at Your Pace
- ✅ **Level 1 (Basics)**: Essential - Don't skip!
- ✅ **Level 2 (Intermediate)**: Important for real projects
- 🔄 **Level 3 (Advanced)**: When you need multi-agent
- 🚀 **Level 4 (Expert)**: For production deployments

## 📊 Progress Tracker

Track your learning:
- [ ] 01_basic_kernel.py
- [ ] 02_basic_agent.py
- [ ] 03_single_function.py
- [ ] 04_multiple_plugins.py
- [ ] 05_function_calling.py
- [ ] 06_chat_history.py
- [ ] 07_multi_agent_orchestration.py (coming soon)
- [ ] 08_custom_strategies.py (coming soon)
- [ ] 09_complex_workflows.py (coming soon)
- [ ] 10_custom_orchestration.py (coming soon)
- [ ] 11_state_management.py (coming soon)
- [ ] 12_production_optimization.py (coming soon)

## 🎓 Learning Tips

### For Beginners
1. **Don't rush** - Take your time with Level 1
2. **Type the code** - Don't just copy-paste
3. **Read comments** - They explain WHY, not just WHAT
4. **Run examples** - See it in action
5. **Experiment** - Change things and observe

### For Intermediate Learners
1. **Modify examples** - Make them your own
2. **Combine concepts** - Mix ideas from different lessons
3. **Build projects** - Apply what you learn
4. **Read documentation** - Dive deeper into concepts

### For Advanced Learners
1. **Challenge yourself** - Try complex scenarios
2. **Optimize** - Make code better
3. **Share knowledge** - Teach others
4. **Contribute** - Build on these examples

## 🔧 Setup Requirements

### Environment Variables
```bash
# Windows
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
set AZURE_OPENAI_API_KEY=your-api-key
set AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4

# Linux/Mac
export AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
export AZURE_OPENAI_API_KEY=your-api-key
export AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4
```

### Install Dependencies
```bash
pip install semantic-kernel
```

## 📖 Additional Resources

- **Cheatsheet**: `../SEMANTIC_KERNEL_CHEATSHEET.md`
- **Full Examples**: `../semantic_kernel_example.py`
- **Comparison Guide**: `../THREE_FRAMEWORKS_COMPARISON.md`
- **Official Docs**: https://learn.microsoft.com/semantic-kernel/

## 💡 What You'll Build

By completing all lessons, you'll be able to:
- ✅ Create and configure Kernels
- ✅ Build agents with custom behaviors
- ✅ Add tools/plugins to agents
- ✅ Manage conversations with ChatHistory
- ✅ Control function calling behavior
- ✅ Orchestrate multiple agents
- ✅ Build production-ready AI applications

## 🎯 Quick Start

```python
# The pattern you'll master:

# 1. Create Kernel
kernel = Kernel()
kernel.add_service(AzureChatCompletion())

# 2. Add Plugins
kernel.add_plugin(MyPlugin(), "PluginName")

# 3. Create Agent
agent = ChatCompletionAgent(kernel=kernel, ...)

# 4. Use It!
response = await agent.invoke("Your question")
```

## 🤔 Need Help?

1. **Read the code comments** - They're detailed!
2. **Check the cheatsheet** - Quick reference
3. **Review official docs** - Deep dive
4. **Experiment** - Learn by doing

## ✨ Ready?

**Start with: `01_basic_kernel.py`**

Good luck on your Semantic Kernel journey! 🚀

---

*Created for hands-on learning*  
*Progress at your own pace*  
*Have fun building!*


