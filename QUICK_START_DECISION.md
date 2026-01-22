# Quick Start Decision Guide

**Just tell me what to use!** ⚡

---

## 🎯 The 30-Second Answer

### For most people starting in 2024/2025:

```
┌────────────────────────────────────────────┐
│                                            │
│     👉 Use Agent Framework 👈              │
│                                            │
│     Why? It's the newest, simplest,        │
│     and Microsoft's future direction       │
│                                            │
└────────────────────────────────────────────┘
```

### Unless:

1. **You work for a big company** → Use **Semantic Kernel**
2. **You're doing research** → Use **AutoGen**  
3. **You already have code** → Keep using what you have!

---

## 🚀 Get Started in 5 Minutes

### Option 1: Agent Framework (Recommended)

```bash
# Install
pip install agent-framework

# Set environment
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
set AZURE_OPENAI_API_KEY=your-key

# Run example
python microsoft_agent_framework_example.py

# Or learn step-by-step
python AgentFramework/01_basic_chatagent.py
```

### Option 2: Semantic Kernel (Enterprise)

```bash
# Install
pip install semantic-kernel

# Set environment (same as above)

# Run all-in-one example
python Kernel/ALL_IN_ONE_COMPLETE_EXAMPLE.py

# Or learn step-by-step
python Kernel/01_basic_kernel.py
```

### Option 3: AutoGen (Research)

```bash
# Install
pip install pyautogen

# Set environment
set OPENAI_API_KEY=your-key

# Run example
python autogen_example.py

# Or learn step-by-step
python AutoGen/01_basic_conversable_agent.py
```

---

## 🎓 Learning Paths

### Path A: "I want to learn quickly!"
1. Read `WHEN_TO_USE_WHAT_SIMPLE_GUIDE.md` (5 min)
2. Run an ALL_IN_ONE example (10 min)
3. Start building! (∞)

### Path B: "I want to understand deeply"
1. Read `MICROSOFT_AI_FRAMEWORK_EVOLUTION.md` (10 min)
2. Read `THREE_FRAMEWORKS_COMPARISON.md` (15 min)
3. Work through folder lessons (6 hours)
4. Master everything! (∞)

### Path C: "I just need to make a decision"
1. Read `FRAMEWORK_DECISION_FLOWCHART.md` (3 min)
2. Answer 3 questions
3. Done! ✓

---

## 📋 Quick Reference Table

| Your Situation | Use This | Why |
|----------------|----------|-----|
| New project | Agent Framework | Modern, simple, workflows |
| Big company | Semantic Kernel | Enterprise support |
| Research | AutoGen | Cutting-edge features |
| Need workflows | Agent Framework | Only option! |
| Need stability | Semantic Kernel | Most mature |
| Want simplest code | Agent Framework | Least code needed |
| Have existing code | Keep it | All supported! |

---

## 🎬 Just Get Started!

Stop overthinking! Pick one and start:

```python
# Agent Framework (recommended)
from agent_framework.azure import AzureOpenAIChatClient
from azure.identity import AzureCliCredential

agent = AzureOpenAIChatClient(
    credential=AzureCliCredential()
).create_agent(instructions="You are helpful")

result = await agent.run("Hello!")
print(result.text)
```

**That's it! You're coding with AI!** 🎉

---

## ❓ Still Unsure?

**Default answer: Agent Framework**

It's the newest, it's simple, it has workflows, and it's where Microsoft is going.

You can always switch later if needed - all three frameworks work together!

---

**Now stop reading and start coding!** 💻🚀

