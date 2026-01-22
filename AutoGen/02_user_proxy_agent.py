"""
================================================================================
02 - User Proxy Agent
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ What is a User Proxy Agent?
✓ Human input modes (NEVER, ALWAYS, TERMINATE)
✓ How agents communicate with each other
✓ The initiate_chat pattern

CONCEPTS COVERED:
----------------
- User Proxy pattern
- human_input_mode options
- Agent-to-agent communication
- initiate_chat() method
- Conversation flow

TIME: 15 minutes | DIFFICULTY: ⭐

================================================================================
"""

import os
from autogen import ConversableAgent


# ============================================================================
# CONCEPT 1: What is a User Proxy Agent?
# ============================================================================
"""
User Proxy Agent = An agent that represents the USER or executes actions.

Think of it like this:

┌─────────────┐         ┌──────────────┐
│  Assistant  │ ←──────→│  User Proxy  │
│  (has LLM)  │  talk   │  (no LLM)    │
└─────────────┘         └──────────────┘
     ↓                        ↓
  Thinks &               Executes
  Suggests              Actions/Tools

The User Proxy:
✓ Doesn't have an LLM (usually)
✓ Executes tools/code
✓ Represents human input
✓ Manages conversation flow

It's the "executor" while Assistant is the "thinker"!
"""


# ============================================================================
# CONCEPT 2: Creating a User Proxy Agent
# ============================================================================

def example_1_basic_user_proxy():
    """
    Create a basic User Proxy Agent.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Basic User Proxy Agent")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # STEP 1: Create User Proxy (no LLM)
    # -----------------------------------------------------------------------
    
    user_proxy = ConversableAgent(
        name="UserProxy",
        llm_config=False,              # ← No LLM needed!
        human_input_mode="NEVER",      # ← Don't ask for human input
    )
    
    print("✅ Created a User Proxy Agent!")
    print(f"   Name: {user_proxy.name}")
    print(f"   Has LLM: {user_proxy.llm_config is not False}")
    print(f"   Human Input Mode: NEVER")
    
    # OBSERVATION:
    # This agent can't "think" (no LLM), but it can:
    # - Execute tools/functions
    # - Relay messages
    # - Manage conversation flow


# ============================================================================
# CONCEPT 3: Human Input Modes
# ============================================================================

def example_2_human_input_modes():
    """
    Explore the three human input modes.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Human Input Modes")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # MODE 1: NEVER (fully automated)
    # -----------------------------------------------------------------------
    never_agent = ConversableAgent(
        name="NeverAskHuman",
        llm_config=False,
        human_input_mode="NEVER",  # ← Never ask for human input
    )
    
    # -----------------------------------------------------------------------
    # MODE 2: ALWAYS (always ask human)
    # -----------------------------------------------------------------------
    always_agent = ConversableAgent(
        name="AlwaysAskHuman",
        llm_config=False,
        human_input_mode="ALWAYS",  # ← Always ask for human input
    )
    
    # -----------------------------------------------------------------------
    # MODE 3: TERMINATE (ask only on termination)
    # -----------------------------------------------------------------------
    terminate_agent = ConversableAgent(
        name="AskOnTerminate",
        llm_config=False,
        human_input_mode="TERMINATE",  # ← Ask when conversation wants to end
    )
    
    print("✅ Created agents with different human input modes!")
    print("\n📋 WHEN TO USE EACH MODE:")
    print("\n   NEVER:")
    print("   - Fully automated workflows")
    print("   - Tool execution agents")
    print("   - No human intervention needed")
    
    print("\n   ALWAYS:")
    print("   - Human approval for every step")
    print("   - High-stakes decisions")
    print("   - Interactive debugging")
    
    print("\n   TERMINATE:")
    print("   - Human reviews final result")
    print("   - Approve before completing task")
    print("   - Quality control checkpoint")


# ============================================================================
# CONCEPT 4: Two-Agent Communication
# ============================================================================

def example_3_two_agent_chat():
    """
    Create two agents that talk to each other!
    This is the CORE pattern in AutoGen.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Two-Agent Communication")
    print("="*70)
    
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Skipping (no API key) - but here's how it works:")
        print("""
        # Create assistant (has LLM)
        assistant = ConversableAgent(
            name="Assistant",
            system_message="You are helpful.",
            llm_config={"config_list": config_list}
        )
        
        # Create user proxy (no LLM)
        user_proxy = ConversableAgent(
            name="UserProxy",
            llm_config=False,
            human_input_mode="NEVER"
        )
        
        # Start conversation!
        user_proxy.initiate_chat(
            assistant,
            message="Hello, can you help me?"
        )
        """)
        return
    
    # -----------------------------------------------------------------------
    # STEP 1: Create Assistant Agent (has LLM)
    # -----------------------------------------------------------------------
    config_list = [
        {
            "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ]
    
    assistant = ConversableAgent(
        name="Assistant",
        system_message="You are a helpful AI assistant. Keep responses brief.",
        llm_config={"config_list": config_list},
    )
    
    # -----------------------------------------------------------------------
    # STEP 2: Create User Proxy Agent (no LLM)
    # -----------------------------------------------------------------------
    user_proxy = ConversableAgent(
        name="UserProxy",
        llm_config=False,
        human_input_mode="NEVER",
        max_consecutive_auto_reply=1,  # ← Only reply once, then stop
    )
    
    print("✅ Created two agents!")
    print(f"   {assistant.name}: Has LLM, can think")
    print(f"   {user_proxy.name}: No LLM, manages flow")
    
    # -----------------------------------------------------------------------
    # STEP 3: Start the conversation!
    # -----------------------------------------------------------------------
    print("\n🔄 Starting conversation...")
    print("-" * 70)
    
    user_proxy.initiate_chat(
        assistant,
        message="Tell me a fun fact about Python programming in one sentence.",
    )
    
    print("-" * 70)
    print("✅ Conversation complete!")
    
    # WHAT HAPPENED:
    # 1. UserProxy sends message to Assistant
    # 2. Assistant (with LLM) generates response
    # 3. UserProxy receives it
    # 4. Conversation ends (max_consecutive_auto_reply=1)


# ============================================================================
# CONCEPT 5: Controlling Conversation Length
# ============================================================================

def example_4_conversation_control():
    """
    Control how long conversations run.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Controlling Conversation Length")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Skipping (no API key)")
        return
    
    config_list = [
        {
            "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ]
    
    # -----------------------------------------------------------------------
    # Option 1: max_consecutive_auto_reply
    # -----------------------------------------------------------------------
    # This controls how many times the agent auto-replies
    
    limited_proxy = ConversableAgent(
        name="LimitedProxy",
        llm_config=False,
        human_input_mode="NEVER",
        max_consecutive_auto_reply=3,  # ← Max 3 auto-replies
    )
    
    # -----------------------------------------------------------------------
    # Option 2: is_termination_msg
    # -----------------------------------------------------------------------
    # This defines when conversation should end
    
    smart_proxy = ConversableAgent(
        name="SmartProxy",
        llm_config=False,
        human_input_mode="NEVER",
        is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", ""),
    )
    
    # -----------------------------------------------------------------------
    # Option 3: Both combined!
    # -----------------------------------------------------------------------
    best_proxy = ConversableAgent(
        name="BestProxy",
        llm_config=False,
        human_input_mode="NEVER",
        max_consecutive_auto_reply=10,  # Safety limit
        is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", ""),
    )
    
    print("✅ Created agents with different conversation controls!")
    print("\n📋 CONTROL METHODS:")
    print("\n   max_consecutive_auto_reply:")
    print("   - Hard limit on auto-replies")
    print("   - Prevents infinite loops")
    
    print("\n   is_termination_msg:")
    print("   - Checks message content")
    print("   - Ends when condition met")
    print("   - More intelligent stopping")
    
    print("\n   Combined:")
    print("   - Best of both worlds!")
    print("   - Smart stopping + safety limit")


# ============================================================================
# CONCEPT 6: Termination Messages
# ============================================================================

def example_5_termination_patterns():
    """
    Common termination message patterns.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Termination Patterns")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # Pattern 1: Look for keyword
    # -----------------------------------------------------------------------
    keyword_termination = lambda msg: "TERMINATE" in msg.get("content", "")
    
    # -----------------------------------------------------------------------
    # Pattern 2: Case-insensitive keyword
    # -----------------------------------------------------------------------
    case_insensitive = lambda msg: "terminate" in msg.get("content", "").lower()
    
    # -----------------------------------------------------------------------
    # Pattern 3: Multiple keywords
    # -----------------------------------------------------------------------
    multi_keyword = lambda msg: any(
        word in msg.get("content", "").upper() 
        for word in ["TERMINATE", "DONE", "COMPLETE", "FINISHED"]
    )
    
    # -----------------------------------------------------------------------
    # Pattern 4: No content (empty response)
    # -----------------------------------------------------------------------
    empty_content = lambda msg: not msg.get("content")
    
    # -----------------------------------------------------------------------
    # Pattern 5: Combined conditions
    # -----------------------------------------------------------------------
    smart_termination = lambda msg: (
        msg.get("content") is not None and
        ("TERMINATE" in msg["content"] or len(msg["content"]) < 5)
    )
    
    print("✅ Common termination patterns defined!")
    print("\n📋 PATTERNS:")
    print("""
    1. Keyword: Look for "TERMINATE"
    2. Case-insensitive: "terminate", "TERMINATE", "Terminate"
    3. Multiple keywords: TERMINATE, DONE, COMPLETE, FINISHED
    4. Empty content: Response is empty
    5. Smart: Combine multiple conditions
    """)
    
    # You'll use these with:
    # agent = ConversableAgent(
    #     ...,
    #     is_termination_msg=keyword_termination
    # )


# ============================================================================
# CONCEPT 7: The Conversation Flow
# ============================================================================

def example_6_conversation_flow():
    """
    Understand the complete conversation flow.
    """
    print("\n" + "="*70)
    print("EXAMPLE 6: Understanding Conversation Flow")
    print("="*70)
    
    print("\n📊 TYPICAL FLOW:")
    print("""
    ┌──────────────────────────────────────────────────────────┐
    │                    CONVERSATION FLOW                      │
    └──────────────────────────────────────────────────────────┘
    
    1️⃣  UserProxy.initiate_chat(Assistant, message="...")
        │
        ├─→ UserProxy sends message to Assistant
        │
    2️⃣  Assistant receives message
        │
        ├─→ Assistant calls LLM
        │
        ├─→ LLM generates response
        │
        ├─→ Assistant sends response back
        │
    3️⃣  UserProxy receives response
        │
        ├─→ Check: is_termination_msg? → YES → STOP
        │                              → NO  → Continue
        │
        ├─→ Check: max_consecutive_auto_reply reached? → YES → STOP
        │                                               → NO  → Continue
        │
        ├─→ If ALWAYS mode: Ask human for input
        │
        └─→ Loop back to step 2 (if continuing)
    
    ═══════════════════════════════════════════════════════════
    
    KEY POINTS:
    • UserProxy initiates and manages the flow
    • Assistant does the "thinking" (LLM)
    • Termination conditions control when to stop
    • human_input_mode controls human involvement
    """)


# ============================================================================
# PUTTING IT ALL TOGETHER
# ============================================================================

def example_7_real_world_example():
    """
    A real-world example combining everything.
    """
    print("\n" + "="*70)
    print("EXAMPLE 7: Real-World Pattern")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Skipping (no API key)")
        return
    
    # -----------------------------------------------------------------------
    # Create a well-configured assistant
    # -----------------------------------------------------------------------
    config_list = [
        {
            "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ]
    
    assistant = ConversableAgent(
        name="TechAssistant",
        system_message=(
            "You are a helpful technical assistant. "
            "Provide accurate, concise answers about programming. "
            "When your answer is complete, end with 'TERMINATE'."
        ),
        llm_config={"config_list": config_list},
    )
    
    # -----------------------------------------------------------------------
    # Create a well-configured user proxy
    # -----------------------------------------------------------------------
    user_proxy = ConversableAgent(
        name="User",
        llm_config=False,
        human_input_mode="NEVER",
        max_consecutive_auto_reply=5,  # Safety limit
        is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", ""),
    )
    
    print("✅ Created production-ready agents!")
    print("\n🔄 Starting conversation...")
    print("-" * 70)
    
    user_proxy.initiate_chat(
        assistant,
        message="What's the difference between a list and a tuple in Python? Be brief.",
    )
    
    print("-" * 70)
    print("✅ Conversation complete!")


# ============================================================================
# MAIN FUNCTION
# ============================================================================

def main():
    """
    Run all examples.
    """
    print("\n" + "="*70)
    print("02 - USER PROXY AGENT")
    print("Learning agent communication patterns")
    print("="*70)
    
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("\n⚠️  Note: Some examples need OPENAI_API_KEY")
        print("Set it using: set OPENAI_API_KEY=your-key\n")
    
    # Run examples
    example_1_basic_user_proxy()
    example_2_human_input_modes()
    example_3_two_agent_chat()
    example_4_conversation_control()
    example_5_termination_patterns()
    example_6_conversation_flow()
    example_7_real_world_example()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ User Proxy = executor, Assistant = thinker
    ✅ human_input_mode: NEVER, ALWAYS, TERMINATE
    ✅ initiate_chat() starts conversations
    ✅ max_consecutive_auto_reply controls conversation length
    ✅ is_termination_msg defines when to stop
    ✅ The two-agent pattern is AutoGen's foundation
    
    📝 NEXT STEPS:
    ✓ Run: python 02_user_proxy_agent.py
    ✓ Experiment: Try different human_input_modes
    ✓ Next lesson: 03_single_tool.py (adding tools!)
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    main()

