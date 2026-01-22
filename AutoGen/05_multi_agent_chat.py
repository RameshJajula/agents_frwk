"""
================================================================================
05 - Multi-Agent Chat
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ Multi-agent conversation patterns
✓ Different agent roles and personalities
✓ Conversation orchestration
✓ When to use multiple agents
✓ Agent collaboration patterns

CONCEPTS COVERED:
----------------
- Multi-agent systems
- Agent specialization
- Conversation handoff
- Collaborative problem solving
- Real-world patterns

TIME: 30 minutes | DIFFICULTY: ⭐⭐⭐

================================================================================
"""

import os
from autogen import ConversableAgent


# ============================================================================
# CONCEPT 1: Why Multiple Agents?
# ============================================================================
"""
Single Agent:
    User → Agent → Response
    
Multi-Agent:
    User → Agent₁ → Agent₂ → Agent₃ → Response
    
WHY use multiple agents?

✓ SPECIALIZATION
  - Agent₁: Research expert
  - Agent₂: Writing expert
  - Agent₃: Review expert
  
✓ DIVIDE & CONQUER
  - Break complex tasks into steps
  - Each agent handles one step
  
✓ QUALITY IMPROVEMENT
  - One agent creates, another reviews
  - Iterative improvement

✓ DIFFERENT PERSPECTIVES
  - Technical view
  - Business view
  - User view

Example: Writing an article
  Researcher → gathers facts
       ↓
  Writer → writes draft
       ↓
  Reviewer → checks quality
       ↓
  Final Article!
"""


# ============================================================================
# CONCEPT 2: Basic Two-Agent Collaboration
# ============================================================================

def example_1_basic_collaboration():
    """
    Two agents with different roles collaborate.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Basic Two-Agent Collaboration")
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
    # Agent 1: Joke Generator
    # -----------------------------------------------------------------------
    joke_maker = ConversableAgent(
        name="JokeMaker",
        system_message=(
            "You are a comedian who creates short, funny jokes. "
            "When asked, create one joke and end with 'DONE'."
        ),
        llm_config={"config_list": config_list},
        human_input_mode="NEVER",
    )
    
    # -----------------------------------------------------------------------
    # Agent 2: Joke Reviewer
    # -----------------------------------------------------------------------
    joke_reviewer = ConversableAgent(
        name="JokeReviewer",
        system_message=(
            "You are a comedy critic who reviews jokes. "
            "Rate the joke and provide feedback. "
            "End with 'TERMINATE' when done reviewing."
        ),
        llm_config={"config_list": config_list},
        human_input_mode="NEVER",
        is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", ""),
        max_consecutive_auto_reply=2,
    )
    
    print("✅ Created two specialized agents!")
    print(f"   1. {joke_maker.name}: Creates jokes")
    print(f"   2. {joke_reviewer.name}: Reviews jokes")
    
    # -----------------------------------------------------------------------
    # Start conversation: Reviewer asks Joke Maker
    # -----------------------------------------------------------------------
    print("\n🔄 Starting collaboration...")
    print("-" * 70)
    
    joke_reviewer.initiate_chat(
        joke_maker,
        message="Tell me a joke about programming.",
    )
    
    print("-" * 70)
    print("✅ Collaboration complete!")
    
    print("\n📊 WHAT HAPPENED:")
    print("""
    1. JokeReviewer sends request to JokeMaker
    2. JokeMaker creates a joke
    3. JokeReviewer receives joke and reviews it
    4. Conversation ends (TERMINATE)
    """)


# ============================================================================
# CONCEPT 3: Writer-Reviewer Pattern
# ============================================================================

def example_2_writer_reviewer():
    """
    Classic pattern: One agent writes, another reviews.
    This is VERY common in real applications!
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Writer-Reviewer Pattern")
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
    # Writer Agent
    # -----------------------------------------------------------------------
    writer = ConversableAgent(
        name="Writer",
        system_message=(
            "You are a technical writer. "
            "Write clear, concise content based on requests. "
            "When you receive feedback, revise your work. "
            "End with 'DRAFT COMPLETE' when you're done writing."
        ),
        llm_config={"config_list": config_list},
        human_input_mode="NEVER",
    )
    
    # -----------------------------------------------------------------------
    # Reviewer Agent
    # -----------------------------------------------------------------------
    reviewer = ConversableAgent(
        name="Reviewer",
        system_message=(
            "You are a content reviewer. "
            "Review content for clarity and accuracy. "
            "Provide specific, actionable feedback. "
            "If content is good, say 'APPROVED' and end with 'TERMINATE'. "
            "If needs work, provide feedback."
        ),
        llm_config={"config_list": config_list},
        human_input_mode="NEVER",
        is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", ""),
        max_consecutive_auto_reply=3,
    )
    
    print("✅ Created Writer-Reviewer pair!")
    
    # -----------------------------------------------------------------------
    # Start review process
    # -----------------------------------------------------------------------
    print("\n🔄 Starting write-review cycle...")
    print("-" * 70)
    
    reviewer.initiate_chat(
        writer,
        message="Write a 2-sentence explanation of what an API is.",
    )
    
    print("-" * 70)
    print("✅ Write-review cycle complete!")


# ============================================================================
# CONCEPT 4: Three-Agent Pipeline
# ============================================================================

def example_3_three_agent_pipeline():
    """
    Three agents in sequence: Research → Write → Review
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Three-Agent Pipeline")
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
    # Agent 1: Researcher (gathers information)
    # -----------------------------------------------------------------------
    researcher = ConversableAgent(
        name="Researcher",
        system_message=(
            "You are a researcher. "
            "Provide factual, accurate information on topics. "
            "Keep it brief and factual. "
            "End with 'RESEARCH DONE'."
        ),
        llm_config={"config_list": config_list},
        human_input_mode="NEVER",
        max_consecutive_auto_reply=1,
    )
    
    # -----------------------------------------------------------------------
    # Agent 2: Writer (creates content from research)
    # -----------------------------------------------------------------------
    writer = ConversableAgent(
        name="ContentWriter",
        system_message=(
            "You are a content writer. "
            "Take research and turn it into engaging content. "
            "End with 'CONTENT DONE'."
        ),
        llm_config={"config_list": config_list},
        human_input_mode="NEVER",
        max_consecutive_auto_reply=1,
    )
    
    # -----------------------------------------------------------------------
    # Agent 3: Editor (final review and polish)
    # -----------------------------------------------------------------------
    editor = ConversableAgent(
        name="Editor",
        system_message=(
            "You are an editor. "
            "Review content for quality and make it excellent. "
            "Provide final polished version. "
            "End with 'TERMINATE'."
        ),
        llm_config={"config_list": config_list},
        human_input_mode="NEVER",
        is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", ""),
        max_consecutive_auto_reply=1,
    )
    
    print("✅ Created three-agent pipeline!")
    print(f"   1. {researcher.name} → gather facts")
    print(f"   2. {writer.name} → create content")
    print(f"   3. {editor.name} → polish")
    
    print("\n🔄 Starting pipeline... (This is a simplified demo)")
    print("-" * 70)
    
    # Note: This is a simplified demo of sequential pattern
    # In real use, you'd chain these properly
    editor.initiate_chat(
        researcher,
        message="Research Python's key features in 2 sentences.",
    )
    
    print("-" * 70)
    print("✅ Pipeline demo complete!")
    
    print("\n💡 NOTE:")
    print("""
    For true sequential pipelines with handoffs, you'll use:
    - GroupChat (Lesson 07)
    - Sequential Chat patterns (Lesson 10)
    
    This example shows the concept!
    """)


# ============================================================================
# CONCEPT 5: Specialized Agents
# ============================================================================

def example_4_specialized_agents():
    """
    Create agents with very specific expertise.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Specialized Agents")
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
    # Python Expert
    # -----------------------------------------------------------------------
    python_expert = ConversableAgent(
        name="PythonExpert",
        system_message=(
            "You are a Python programming expert. "
            "Provide accurate, detailed Python advice. "
            "Use code examples. "
            "End with 'PYTHON ANSWER COMPLETE'."
        ),
        llm_config={"config_list": config_list},
        human_input_mode="NEVER",
        max_consecutive_auto_reply=1,
    )
    
    # -----------------------------------------------------------------------
    # SQL Expert
    # -----------------------------------------------------------------------
    sql_expert = ConversableAgent(
        name="SQLExpert",
        system_message=(
            "You are a SQL database expert. "
            "Provide accurate SQL query advice. "
            "Use query examples. "
            "End with 'SQL ANSWER COMPLETE'."
        ),
        llm_config={"config_list": config_list},
        human_input_mode="NEVER",
        max_consecutive_auto_reply=1,
    )
    
    # -----------------------------------------------------------------------
    # Coordinator (routes questions to right expert)
    # -----------------------------------------------------------------------
    coordinator = ConversableAgent(
        name="Coordinator",
        system_message=(
            "You are a coordinator. "
            "When you get a technical question, acknowledge it briefly. "
            "End with 'TERMINATE'."
        ),
        llm_config={"config_list": config_list},
        human_input_mode="NEVER",
        is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", ""),
        max_consecutive_auto_reply=2,
    )
    
    print("✅ Created specialized expert agents!")
    print(f"   1. {python_expert.name}: Python questions")
    print(f"   2. {sql_expert.name}: SQL questions")
    print(f"   3. {coordinator.name}: Routes questions")
    
    # -----------------------------------------------------------------------
    # Test with Python expert
    # -----------------------------------------------------------------------
    print("\n🔄 Testing Python expert...")
    print("-" * 70)
    
    coordinator.initiate_chat(
        python_expert,
        message="How do I create a list in Python? One sentence.",
    )
    
    print("-" * 70)
    print("✅ Expert consultation complete!")


# ============================================================================
# CONCEPT 6: Multi-Agent Patterns
# ============================================================================

def example_5_multi_agent_patterns():
    """
    Overview of common multi-agent patterns.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Common Multi-Agent Patterns")
    print("="*70)
    
    print("\n📊 MULTI-AGENT PATTERNS:")
    print("""
    1️⃣  SEQUENTIAL (Pipeline)
        A → B → C → Result
        Example: Research → Write → Review
    
    2️⃣  PARALLEL (Multiple Perspectives)
        ┌─ A ─┐
        B     ├─→ Combine → Result
        └─ C ─┘
        Example: Multiple experts give opinions
    
    3️⃣  ITERATIVE (Refinement)
        A ⟷ B (back and forth until satisfied)
        Example: Writer ⟷ Reviewer
    
    4️⃣  HIERARCHICAL (Manager + Workers)
        Manager
        ├─ Worker₁
        ├─ Worker₂
        └─ Worker₃
        Example: Coordinator assigns tasks
    
    5️⃣  COLLABORATIVE (Group Discussion)
        A ⟷ B
         ⟍⟋
          C
        Example: Team brainstorming
    """)


# ============================================================================
# CONCEPT 7: When to Use Multi-Agent
# ============================================================================

def example_6_when_to_use():
    """
    Decision guide for using multiple agents.
    """
    print("\n" + "="*70)
    print("EXAMPLE 6: When to Use Multi-Agent Systems")
    print("="*70)
    
    print("\n✅ USE MULTI-AGENT WHEN:")
    print("""
    ✓ Task needs multiple steps
      Example: Research → Analyze → Report
    
    ✓ Need different expertise
      Example: Code review (correctness + security + performance)
    
    ✓ Quality improvement through iteration
      Example: Write → Review → Revise
    
    ✓ Complex decision making
      Example: Multiple perspectives needed
    
    ✓ Workload distribution
      Example: Process 100 items in parallel
    """)
    
    print("\n❌ DON'T USE MULTI-AGENT WHEN:")
    print("""
    ❌ Simple, single-step task
       Example: "What's 2+2?" - Just use one agent!
    
    ❌ No clear separation of concerns
       Example: Task doesn't break into parts
    
    ❌ High cost sensitivity
       Example: Each agent call costs money
    
    ❌ Speed is critical
       Example: Real-time responses needed
    """)


# ============================================================================
# CONCEPT 8: Best Practices
# ============================================================================

def example_7_best_practices():
    """
    Best practices for multi-agent systems.
    """
    print("\n" + "="*70)
    print("EXAMPLE 7: Multi-Agent Best Practices")
    print("="*70)
    
    print("\n💡 BEST PRACTICES:")
    print("""
    1️⃣  CLEAR AGENT ROLES
        ✓ Each agent has ONE clear responsibility
        ✓ No overlap in duties
        ✓ Well-defined system messages
    
    2️⃣  PROPER TERMINATION
        ✓ Define clear end conditions
        ✓ Use TERMINATE keyword
        ✓ Set max_consecutive_auto_reply as safety
    
    3️⃣  CONVERSATION CONTROL
        ✓ Limit reply chains (prevent runaway)
        ✓ Use is_termination_msg
        ✓ Monitor token usage
    
    4️⃣  ERROR HANDLING
        ✓ Catch exceptions
        ✓ Provide fallbacks
        ✓ Log conversations for debugging
    
    5️⃣  COST MANAGEMENT
        ✓ Use cheaper models where possible
        ✓ Cache results
        ✓ Limit conversation length
    
    6️⃣  TESTING
        ✓ Test each agent individually
        ✓ Test agent interactions
        ✓ Monitor quality of results
    """)


# ============================================================================
# CONCEPT 9: AutoGen vs Semantic Kernel
# ============================================================================

def example_8_comparison():
    """
    Compare multi-agent approaches.
    """
    print("\n" + "="*70)
    print("EXAMPLE 8: AutoGen vs Semantic Kernel Multi-Agent")
    print("="*70)
    
    print("\n📊 COMPARISON:")
    print("""
    AUTOGEN:
    ┌─────────────────────────────────────┐
    │ initiate_chat() for 2-agent         │
    │ GroupChat for multiple agents       │
    │ Very flexible conversation patterns │
    │ Research-oriented                   │
    └─────────────────────────────────────┘
    
    SEMANTIC KERNEL:
    ┌─────────────────────────────────────┐
    │ AgentGroupChat                      │
    │ Pre-built orchestration patterns    │
    │ Selection & Termination strategies  │
    │ Production-oriented                 │
    └─────────────────────────────────────┘
    
    KEY DIFFERENCES:
    
    AutoGen:
    - More manual control
    - Flexible conversation flows
    - Great for experimentation
    
    Semantic Kernel:
    - More structured
    - Built-in patterns
    - Great for production
    """)


# ============================================================================
# MAIN FUNCTION
# ============================================================================

def main():
    """
    Run all examples.
    """
    print("\n" + "="*70)
    print("05 - MULTI-AGENT CHAT")
    print("Learning agent collaboration patterns")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("\n⚠️  Note: Examples need OPENAI_API_KEY\n")
    
    # Run examples
    example_1_basic_collaboration()
    example_2_writer_reviewer()
    example_3_three_agent_pipeline()
    example_4_specialized_agents()
    example_5_multi_agent_patterns()
    example_6_when_to_use()
    example_7_best_practices()
    example_8_comparison()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ Multi-agent for specialization and quality
    ✅ Common patterns: Sequential, Parallel, Iterative
    ✅ Writer-Reviewer is a powerful pattern
    ✅ Each agent should have one clear role
    ✅ Use proper termination conditions
    ✅ Consider cost and complexity trade-offs
    ✅ AutoGen is flexible, SK is structured
    
    📝 NEXT STEPS:
    ✓ Run: python 05_multi_agent_chat.py
    ✓ Experiment: Create your own agent teams
    ✓ Next lesson: 06_human_in_loop.py
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    main()

