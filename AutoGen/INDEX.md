# AutoGen Folder - Complete Learning Path

## 📚 What's in This Folder?

This folder contains **hands-on code examples** for learning AutoGen, organized from beginner to expert level.

## 🎯 Learning Path

### 📘 Level 1: Basics (Start Here!)

#### `01_basic_conversable_agent.py` - The Foundation
- ✅ What is a ConversableAgent?
- ✅ Creating your first agent
- ✅ Configuring LLM settings
- ✅ Getting responses
- **Time: 10 minutes**
- **Difficulty: ⭐**

#### `02_user_proxy_agent.py` - Proxy Pattern
- ✅ What is a User Proxy Agent?
- ✅ Human input modes
- ✅ Code execution configuration
- ✅ Agent interaction patterns
- **Time: 15 minutes**
- **Difficulty: ⭐**

#### `03_single_tool.py` - Adding Tools
- ✅ What is a tool in AutoGen?
- ✅ The register_for_llm pattern
- ✅ The register_for_execution pattern
- ✅ Tool calling basics
- **Time: 20 minutes**
- **Difficulty: ⭐⭐**

### 📗 Level 2: Intermediate

#### `04_multiple_tools.py` - Scaling Up
- ✅ Multiple tools registration
- ✅ How agents choose tools
- ✅ Tool organization patterns
- ✅ Working with 3+ tools
- **Time: 25 minutes**
- **Difficulty: ⭐⭐**

#### `05_multi_agent_chat.py` - Agent Collaboration
- ✅ Two-agent conversations
- ✅ initiate_chat pattern
- ✅ Conversation flow control
- ✅ Termination conditions
- **Time: 30 minutes**
- **Difficulty: ⭐⭐⭐**

#### `06_human_in_loop.py` - Human Integration
- ✅ Human input modes (ALWAYS/NEVER/TERMINATE)
- ✅ When to ask for human input
- ✅ Approval workflows
- ✅ Interactive patterns
- **Time: 20 minutes**
- **Difficulty: ⭐⭐**

### 📙 Level 3: Advanced (Coming Soon)

#### `07_group_chat.py` - GroupChat Pattern
- GroupChat setup
- GroupChatManager
- Speaker selection
- **Difficulty: ⭐⭐⭐**

#### `08_nested_chat.py` - Nested Conversations
- Nested chat patterns
- Sub-conversations
- Context management
- **Difficulty: ⭐⭐⭐⭐**

#### `09_code_execution.py` - Code Execution
- Safe code execution
- Docker integration
- Result handling
- **Difficulty: ⭐⭐⭐⭐**

### 📕 Level 4: Expert (Coming Soon)

#### `10_sequential_chat.py` - Sequential Patterns
- Sequential conversations
- Context carryover
- Multi-stage workflows
- **Difficulty: ⭐⭐⭐⭐⭐**

#### `11_custom_speaker_selection.py` - Custom Orchestration
- Custom selection strategies
- Dynamic speaker selection
- Advanced coordination
- **Difficulty: ⭐⭐⭐⭐⭐**

#### `12_production_patterns.py` - Production Ready
- Error handling
- Monitoring & logging
- Performance optimization
- Best practices
- **Difficulty: ⭐⭐⭐⭐⭐**

## 🚀 How to Use This Folder

### Step 1: Start from the Beginning
```bash
# Run the first example
python 01_basic_conversable_agent.py

# Then progress sequentially
python 02_user_proxy_agent.py
python 03_single_tool.py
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
- 🔄 **Level 3 (Advanced)**: When you need complex patterns
- 🚀 **Level 4 (Expert)**: For production deployments

## 📊 Progress Tracker

Track your learning:
- [ ] 01_basic_conversable_agent.py
- [ ] 02_user_proxy_agent.py
- [ ] 03_single_tool.py
- [ ] 04_multiple_tools.py
- [ ] 05_multi_agent_chat.py
- [ ] 06_human_in_loop.py
- [ ] 07_group_chat.py (coming soon)
- [ ] 08_nested_chat.py (coming soon)
- [ ] 09_code_execution.py (coming soon)
- [ ] 10_sequential_chat.py (coming soon)
- [ ] 11_custom_speaker_selection.py (coming soon)
- [ ] 12_production_patterns.py (coming soon)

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
set OPENAI_API_KEY=your-api-key
set OPENAI_MODEL=gpt-4o-mini

# Linux/Mac
export OPENAI_API_KEY=your-api-key
export OPENAI_MODEL=gpt-4o-mini
```

### Install Dependencies
```bash
pip install pyautogen
```

## 📖 Additional Resources

- **Full Examples**: `../autogen_example.py`
- **Comparison Guide**: `../THREE_FRAMEWORKS_COMPARISON.md`
- **Official Docs**: https://microsoft.github.io/autogen/

## 💡 What You'll Build

By completing all lessons, you'll be able to:
- ✅ Create and configure ConversableAgents
- ✅ Build multi-agent systems
- ✅ Register and use tools/functions
- ✅ Manage conversation flows
- ✅ Implement human-in-the-loop patterns
- ✅ Handle code execution safely
- ✅ Build production-ready AI applications

## 🎯 Quick Start Pattern

```python
# The pattern you'll master:

from autogen import ConversableAgent

# 1. Define LLM config
config_list = [{"model": "gpt-4o-mini", "api_key": "..."}]

# 2. Create Assistant Agent
assistant = ConversableAgent(
    name="Assistant",
    llm_config={"config_list": config_list}
)

# 3. Create User Proxy
user_proxy = ConversableAgent(
    name="UserProxy",
    llm_config=False,
    human_input_mode="NEVER"
)

# 4. Register tools (optional)
assistant.register_for_llm(name="my_tool")(my_function)
user_proxy.register_for_execution(name="my_tool")(my_function)

# 5. Start conversation
user_proxy.initiate_chat(assistant, message="Your task")
```

## 🤔 Need Help?

1. **Read the code comments** - They're detailed!
2. **Check official docs** - Deep dive
3. **Experiment** - Learn by doing
4. **Compare with Semantic Kernel** - See different approaches

## ✨ Ready?

**Start with: `01_basic_conversable_agent.py`**

Good luck on your AutoGen journey! 🚀

---

*Created for hands-on learning*  
*Progress at your own pace*  
*Have fun building!*

