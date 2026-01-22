"""
================================================================================
06 - Human-in-the-Loop
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ The three human input modes in depth
✓ When and why to involve humans
✓ Approval workflows
✓ Interactive debugging
✓ Production patterns for human oversight

CONCEPTS COVERED:
----------------
- human_input_mode: NEVER, ALWAYS, TERMINATE
- Human approval workflows
- Interactive sessions
- Quality control
- Safety and governance

TIME: 20 minutes | DIFFICULTY: ⭐⭐

================================================================================
"""

import os
from autogen import ConversableAgent


# ============================================================================
# CONCEPT 1: Why Human-in-the-Loop?
# ============================================================================
"""
Human-in-the-Loop (HITL) = Humans participate in AI workflows

WHY include humans?

✓ SAFETY
  - Prevent harmful actions
  - Review before executing
  - Stop runaway processes

✓ QUALITY CONTROL
  - Verify AI decisions
  - Catch mistakes
  - Ensure accuracy

✓ LEARNING & DEBUGGING
  - See what AI is thinking
  - Understand decision process
  - Debug issues interactively

✓ GOVERNANCE & COMPLIANCE
  - Legal requirements
  - Business approval processes
  - Audit trails

Examples:
  ❌ Auto-delete data → Risky!
  ✅ Ask human before deleting → Safe!
  
  ❌ Auto-send email → Could be wrong!
  ✅ Show draft, ask approval → Better!
"""


# ============================================================================
# CONCEPT 2: The Three Modes (Deep Dive)
# ============================================================================

def example_1_three_modes_explained():
    """
    Understand each human_input_mode in detail.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: The Three Human Input Modes")
    print("="*70)
    
    print("\n📋 MODE 1: NEVER (Fully Automated)")
    print("-" * 70)
    print("""
    human_input_mode="NEVER"
    
    BEHAVIOR:
    • Never asks for human input
    • Runs completely automatically
    • Agent makes all decisions
    
    WHEN TO USE:
    ✓ Fully automated workflows
    ✓ Tool execution agents
    ✓ No risk of harm
    ✓ Production systems (when well-tested)
    
    EXAMPLE:
        agent = ConversableAgent(
            name="AutoAgent",
            llm_config=False,
            human_input_mode="NEVER"
        )
    """)
    
    print("\n📋 MODE 2: ALWAYS (Always Ask)")
    print("-" * 70)
    print("""
    human_input_mode="ALWAYS"
    
    BEHAVIOR:
    • Asks human after EVERY message
    • Human can provide input or continue
    • Human has full control
    
    WHEN TO USE:
    ✓ High-stakes decisions
    ✓ Learning and debugging
    ✓ Interactive sessions
    ✓ When you want to guide the AI
    
    EXAMPLE:
        agent = ConversableAgent(
            name="InteractiveAgent",
            llm_config=False,
            human_input_mode="ALWAYS"
        )
    """)
    
    print("\n📋 MODE 3: TERMINATE (Ask at End)")
    print("-" * 70)
    print("""
    human_input_mode="TERMINATE"
    
    BEHAVIOR:
    • Runs automatically
    • When ready to end, asks human
    • Human can approve or provide more input
    
    WHEN TO USE:
    ✓ Review final results
    ✓ Approval workflows
    ✓ Quality checkpoints
    ✓ Before taking final action
    
    EXAMPLE:
        agent = ConversableAgent(
            name="ApprovalAgent",
            llm_config=False,
            human_input_mode="TERMINATE",
            is_termination_msg=lambda msg: "DONE" in msg.get("content", "")
        )
    """)


# ============================================================================
# CONCEPT 3: NEVER Mode (No Human Input)
# ============================================================================

def example_2_never_mode():
    """
    Fully automated agent - no human involvement.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: NEVER Mode (Fully Automated)")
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
    # Fully automated assistant
    # -----------------------------------------------------------------------
    assistant = ConversableAgent(
        name="AutoAssistant",
        system_message="You are a helpful assistant. Answer briefly and end with 'DONE'.",
        llm_config={"config_list": config_list},
        human_input_mode="NEVER",  # ← No human input!
    )
    
    # -----------------------------------------------------------------------
    # Fully automated user proxy
    # -----------------------------------------------------------------------
    user_proxy = ConversableAgent(
        name="AutoProxy",
        llm_config=False,
        human_input_mode="NEVER",  # ← No human input!
        is_termination_msg=lambda msg: "DONE" in msg.get("content", ""),
        max_consecutive_auto_reply=2,
    )
    
    print("✅ Created fully automated agents (NEVER mode)")
    print("\n🔄 Running automated workflow...")
    print("-" * 70)
    
    user_proxy.initiate_chat(
        assistant,
        message="What is 2+2? One sentence.",
    )
    
    print("-" * 70)
    print("✅ Completed without human input!")


# ============================================================================
# CONCEPT 4: ALWAYS Mode (Maximum Control)
# ============================================================================

def example_3_always_mode():
    """
    Interactive mode - human input at every step.
    Note: This would require actual user input in practice!
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: ALWAYS Mode (Interactive)")
    print("="*70)
    
    print("""
    ⚠️  NOTE: ALWAYS mode requires interactive input!
    
    In practice, it works like this:
    
    1. Agent receives message
    2. Agent generates response
    3. ⏸️  PAUSE - System asks human:
       "Provide feedback to AutoAssistant. Press enter to skip and use auto-reply"
    4. Human can:
       - Provide feedback/guidance
       - Press Enter to accept
       - Type 'exit' to stop
    5. Process repeats
    
    CODE EXAMPLE:
    
        assistant = ConversableAgent(
            name="Assistant",
            llm_config={"config_list": config_list},
            human_input_mode="NEVER"  # Assistant doesn't ask
        )
        
        human_proxy = ConversableAgent(
            name="HumanProxy",
            llm_config=False,
            human_input_mode="ALWAYS",  # ← Human input at EVERY step!
        )
        
        # This will pause for human input after each message
        human_proxy.initiate_chat(
            assistant,
            message="Help me write a poem"
        )
    
    USE CASES:
    ✓ Debugging: See exactly what's happening
    ✓ Learning: Understand AI decision process
    ✓ Guidance: Steer conversation in real-time
    ✓ High-stakes: Full human control
    """)


# ============================================================================
# CONCEPT 5: TERMINATE Mode (Approval Workflow)
# ============================================================================

def example_4_terminate_mode():
    """
    Approval workflow - runs automatically but asks approval at end.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: TERMINATE Mode (Approval Workflow)")
    print("="*70)
    
    print("""
    TERMINATE mode is POWERFUL for approval workflows!
    
    WORKFLOW:
    
    1. Agent works automatically
    2. Agent finishes task
    3. Agent sets termination flag (e.g., says "DONE")
    4. ⏸️  PAUSE - System asks human:
       "Approve this result? (y/n)"
    5. Human reviews and approves/rejects
    
    CODE EXAMPLE:
    
        assistant = ConversableAgent(
            name="TaskAgent",
            system_message="Complete task and end with DONE",
            llm_config={"config_list": config_list},
            human_input_mode="NEVER"
        )
        
        approval_proxy = ConversableAgent(
            name="Approver",
            llm_config=False,
            human_input_mode="TERMINATE",  # ← Ask at termination!
            is_termination_msg=lambda msg: "DONE" in msg.get("content", ""),
        )
        
        approval_proxy.initiate_chat(
            assistant,
            message="Write a 1-sentence summary of AI"
        )
        
        # Output:
        # 1. Agent generates summary
        # 2. Agent says "DONE"
        # 3. System asks: "Approve? (y/n)"
        # 4. Human reviews and decides
    
    PERFECT FOR:
    ✓ Email drafts (review before sending)
    ✓ Code generation (review before running)
    ✓ Purchase approvals
    ✓ Content publication
    """)


# ============================================================================
# CONCEPT 6: When to Use Each Mode
# ============================================================================

def example_5_mode_selection_guide():
    """
    Decision guide for choosing human input mode.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Choosing the Right Mode")
    print("="*70)
    
    print("\n🎯 DECISION TREE:")
    print("""
    Is human oversight needed?
    │
    ├─ NO → Use NEVER
    │  ✓ Reading/analyzing data
    │  ✓ Searching information
    │  ✓ Low-risk calculations
    │  ✓ Well-tested workflows
    │
    └─ YES → Is it high-risk?
       │
       ├─ VERY HIGH → Use ALWAYS
       │  ✓ Financial transactions
       │  ✓ Legal documents
       │  ✓ Medical advice
       │  ✓ Data deletion
       │
       └─ MODERATE → Use TERMINATE
          ✓ Sending emails
          ✓ Publishing content
          ✓ Making recommendations
          ✓ Generating code
    """)
    
    print("\n📊 RISK MATRIX:")
    print("""
    ┌────────────────┬──────────┬────────────┐
    │ Task Type      │ Risk     │ Mode       │
    ├────────────────┼──────────┼────────────┤
    │ Read data      │ Low      │ NEVER      │
    │ Search info    │ Low      │ NEVER      │
    │ Calculate      │ Low      │ NEVER      │
    │ Write draft    │ Medium   │ TERMINATE  │
    │ Send email     │ Medium   │ TERMINATE  │
    │ Update DB      │ High     │ ALWAYS     │
    │ Delete data    │ High     │ ALWAYS     │
    │ Make payment   │ Very High│ ALWAYS     │
    └────────────────┴──────────┴────────────┘
    """)


# ============================================================================
# CONCEPT 7: Combining Modes in Multi-Agent
# ============================================================================

def example_6_combining_modes():
    """
    Use different modes for different agents.
    """
    print("\n" + "="*70)
    print("EXAMPLE 6: Combining Modes in Multi-Agent")
    print("="*70)
    
    print("""
    In multi-agent systems, DIFFERENT agents can have DIFFERENT modes!
    
    EXAMPLE: Content Creation Pipeline
    
    ┌─────────────────────────────────────────────┐
    │ Agent 1: Research Agent                     │
    │ Mode: NEVER (automated research)            │
    │ ↓                                           │
    │ Agent 2: Writer Agent                       │
    │ Mode: NEVER (automated writing)             │
    │ ↓                                           │
    │ Agent 3: Approval Agent                     │
    │ Mode: TERMINATE (human approval at end)     │
    └─────────────────────────────────────────────┘
    
    CODE:
    
        # Automated research
        researcher = ConversableAgent(
            name="Researcher",
            llm_config={"config_list": config_list},
            human_input_mode="NEVER"  # Automated
        )
        
        # Automated writing
        writer = ConversableAgent(
            name="Writer",
            llm_config={"config_list": config_list},
            human_input_mode="NEVER"  # Automated
        )
        
        # Human approval
        approver = ConversableAgent(
            name="Approver",
            llm_config=False,
            human_input_mode="TERMINATE"  # Ask at end!
        )
    
    BENEFITS:
    ✓ Efficiency: Automate what's safe
    ✓ Control: Human approval where needed
    ✓ Flexibility: Mix and match
    """)


# ============================================================================
# CONCEPT 8: Production Best Practices
# ============================================================================

def example_7_production_patterns():
    """
    Best practices for production systems.
    """
    print("\n" + "="*70)
    print("EXAMPLE 7: Production Best Practices")
    print("="*70)
    
    print("\n💡 PRODUCTION PATTERNS:")
    print("""
    1️⃣  START RESTRICTIVE, THEN RELAX
        Development: Use ALWAYS (see everything)
        Testing: Use TERMINATE (approval checks)
        Production: Use NEVER (when confident)
    
    2️⃣  LAYER SAFETY MECHANISMS
        • Human approval (TERMINATE mode)
        • Max reply limits (prevent runaway)
        • Termination conditions
        • Error handling
        • Logging and monitoring
    
    3️⃣  DIFFERENT MODES FOR DIFFERENT ENVIRONMENTS
        Development:  ALWAYS  (interactive debugging)
        Staging:      TERMINATE (review before production)
        Production:   NEVER  (automated)
    
    4️⃣  APPROVAL FOR STATE CHANGES
        Read operations  → NEVER (safe)
        Write operations → TERMINATE (approve)
        Delete operations → ALWAYS (very careful!)
    
    5️⃣  FALLBACK TO HUMAN
        Try automated (NEVER)
        If error/unsure → Ask human (TERMINATE)
    """)


# ============================================================================
# CONCEPT 9: Comparison with Semantic Kernel
# ============================================================================

def example_8_comparison():
    """
    Compare human-in-the-loop patterns.
    """
    print("\n" + "="*70)
    print("EXAMPLE 8: AutoGen vs Semantic Kernel HITL")
    print("="*70)
    
    print("\n📊 COMPARISON:")
    print("""
    AUTOGEN:
    ┌────────────────────────────────────────────┐
    │ Built-in human_input_mode parameter        │
    │ Three clear modes: NEVER, ALWAYS, TERMINATE│
    │ Easy to implement                          │
    │ Flexible conversation control              │
    └────────────────────────────────────────────┘
    
    SEMANTIC KERNEL:
    ┌────────────────────────────────────────────┐
    │ Custom approval plugins/functions          │
    │ More code required                         │
    │ Greater customization possible             │
    │ Better for complex approval workflows      │
    └────────────────────────────────────────────┘
    
    AUTOGEN ADVANTAGE:
    ✓ Built-in, simple to use
    ✓ Three modes cover most cases
    ✓ Less code needed
    
    SEMANTIC KERNEL ADVANTAGE:
    ✓ More customizable
    ✓ Better for complex workflows
    ✓ Production-oriented patterns
    """)


# ============================================================================
# CONCEPT 10: Key Takeaways
# ============================================================================

def example_9_key_takeaways():
    """
    Summary of human-in-the-loop concepts.
    """
    print("\n" + "="*70)
    print("EXAMPLE 9: Key Takeaways")
    print("="*70)
    
    print("""
    🎓 KEY LESSONS:
    
    1. Human-in-the-Loop = Safety and Quality
       • Prevents mistakes
       • Ensures quality
       • Required for high-stakes
    
    2. Three Modes for Different Needs
       • NEVER: Fully automated
       • ALWAYS: Full human control
       • TERMINATE: Approval at end
    
    3. Choose Based on Risk
       • Low risk → NEVER
       • Medium risk → TERMINATE
       • High risk → ALWAYS
    
    4. Mix Modes in Multi-Agent
       • Some agents automated
       • Some with human approval
       • Flexibility!
    
    5. Production Patterns
       • Start restrictive
       • Add safety layers
       • Log everything
       • Fallback to human
    
    6. AutoGen Makes It Easy
       • One parameter: human_input_mode
       • Three clear options
       • Simple to implement
    """)


# ============================================================================
# MAIN FUNCTION
# ============================================================================

def main():
    """
    Run all examples.
    """
    print("\n" + "="*70)
    print("06 - HUMAN-IN-THE-LOOP")
    print("Learning human oversight patterns")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("\n⚠️  Note: Some examples need OPENAI_API_KEY\n")
    
    # Run examples
    example_1_three_modes_explained()
    example_2_never_mode()
    example_3_always_mode()
    example_4_terminate_mode()
    example_5_mode_selection_guide()
    example_6_combining_modes()
    example_7_production_patterns()
    example_8_comparison()
    example_9_key_takeaways()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ Three modes: NEVER, ALWAYS, TERMINATE
    ✅ NEVER = fully automated
    ✅ ALWAYS = human input every step
    ✅ TERMINATE = approval at end
    ✅ Choose mode based on risk level
    ✅ Mix modes in multi-agent systems
    ✅ Production needs safety layers
    ✅ AutoGen makes HITL simple
    
    📝 NEXT STEPS:
    ✓ Run: python 06_human_in_loop.py
    ✓ Experiment: Try different modes
    ✓ Next: Explore Level 3 examples (coming soon!)
    
    🎉 CONGRATULATIONS!
    You've completed Level 1 & 2 (Basics & Intermediate)!
    You now understand:
    • ConversableAgent fundamentals
    • User Proxy patterns
    • Tool/function calling
    • Multiple tools
    • Multi-agent collaboration
    • Human-in-the-loop patterns
    
    You're ready for advanced AutoGen patterns! 🚀
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    main()

