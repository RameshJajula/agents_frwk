"""
================================================================================
07 - Workflow Basics
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ What are workflows? (Unique to Agent Framework!)
✓ Workflows vs Agents - the difference
✓ Executors and Edges concepts
✓ Creating your first workflow
✓ Sequential workflow pattern

CONCEPTS COVERED:
----------------
- Workflow concept
- Executors (processing nodes)
- Edges (connections)
- WorkflowBuilder
- Sequential patterns

TIME: 30 minutes | DIFFICULTY: ⭐⭐⭐

🌟 THIS IS WHAT MAKES AGENT FRAMEWORK SPECIAL! 🌟

================================================================================
"""

import asyncio


# ============================================================================
# CONCEPT 1: What is a Workflow?
# ============================================================================
"""
WORKFLOW = Predefined sequence of steps

Think of it like a factory assembly line:
  Step 1 → Step 2 → Step 3 → Final Product

Real examples:
  • Email processing: Receive → Classify → Route → Respond
  • Order fulfillment: Validate → Charge → Ship → Notify
  • Content creation: Research → Write → Review → Publish

AGENT vs WORKFLOW:

    AGENT (Dynamic):
        User asks → AI decides steps → AI executes
        • AI chooses what to do
        • Different path each time
        • Unpredictable (but smart!)
    
    WORKFLOW (Predefined):
        Input → Step A → Step B → Step C → Output
        • You define the steps
        • Same path every time
        • Predictable and reliable

WHEN TO USE WORKFLOWS:
✓ Business processes with defined steps
✓ Complex orchestration (parallel, conditional)
✓ Need reliability and predictability
✓ Long-running processes
✓ Multi-step pipelines

Agent Framework is the ONLY framework with built-in workflows! 🌟
"""


# ============================================================================
# CONCEPT 2: Core Components
# ============================================================================

def example_1_core_components():
    """
    Understand the building blocks of workflows.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Workflow Core Components")
    print("="*70)
    
    print("\n🔧 THREE CORE COMPONENTS:")
    print("""
    1️⃣  EXECUTORS (Processing Nodes)
        • Individual processing units
        • Do one specific task
        • Can be: AI agents OR custom Python code
        • Like workers in a factory
        
        Examples:
        - UpperCaseExecutor (converts to uppercase)
        - SpamDetectorAgent (classifies emails)
        - DatabaseSaver (saves to database)
    
    2️⃣  EDGES (Connections)
        • Connect executors together
        • Define the flow direction
        • Can have conditions (if/then)
        • Like conveyor belts
        
        Examples:
        - Direct: A → B (always go from A to B)
        - Conditional: A → B (only if condition met)
        - Fan-out: A → B, C, D (go to multiple)
    
    3️⃣  WORKFLOW (The Graph)
        • Directed graph of executors + edges
        • Defines the complete process
        • Built with WorkflowBuilder
        • Like the factory blueprint
    
    
    VISUAL:
    
        [Executor A] ──edge──→ [Executor B] ──edge──→ [Executor C]
             ↑                                              ↓
             └──────────── This is a WORKFLOW ──────────────┘
    """)


# ============================================================================
# EXAMPLE 2: Simplest Workflow
# ============================================================================

async def example_2_simple_workflow():
    """
    Create the simplest possible workflow.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Simplest Workflow")
    print("="*70)
    
    print("""
    Let's create a 2-step workflow:
    
    Step 1: Convert to UPPERCASE
    Step 2: Reverse the text
    
    Example:
        Input: "hello"
        ↓
        Step 1: UPPERCASE → "HELLO"
        ↓
        Step 2: Reverse → "OLLEH"
        ↓
        Output: "OLLEH"
    
    CODE PATTERN:
    
        from agent_framework import executor, WorkflowBuilder, WorkflowContext
        
        # Define executors with @executor decorator
        @executor
        async def step1(text: str, ctx: WorkflowContext[str]):
            result = text.upper()
            await ctx.send_message(result)  # Send to next step
        
        @executor
        async def step2(text: str, ctx: WorkflowContext[None, str]):
            result = text[::-1]
            await ctx.yield_output(result)  # Final output
        
        # Build workflow
        workflow = (
            WorkflowBuilder()
            .set_start_executor(step1)    # Start here
            .add_edge(step1, step2)       # Connect: step1 → step2
            .build()
        )
        
        # Run workflow
        async for event in workflow.run_stream("hello"):
            if hasattr(event, 'data'):
                print(event.data)
    
    OUTPUT: "OLLEH"
    
    💡 KEY CONCEPTS:
    • @executor - marks a function as a workflow step
    • WorkflowContext - provides workflow capabilities
    • ctx.send_message() - send to next executor
    • ctx.yield_output() - produce final output
    • WorkflowBuilder - connects everything together
    """)


# ============================================================================
# EXAMPLE 3: Workflow vs Agent Decision
# ============================================================================

def example_3_workflow_vs_agent():
    """
    When to use workflow vs agent?
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Workflow vs Agent - When to Use What?")
    print("="*70)
    
    print("\n🎯 DECISION GUIDE:")
    print("""
    USE AGENT when:
    ✓ Task is conversational
    ✓ Steps aren't predefined
    ✓ AI should decide what to do
    ✓ Simple request-response
    
    Example: "Help me write an email"
    → Agent decides: check grammar, suggest improvements, etc.
    
    USE WORKFLOW when:
    ✓ Process has defined steps
    ✓ Steps always happen in order
    ✓ Need parallel processing
    ✓ Complex orchestration
    ✓ Business process automation
    
    Example: "Process incoming email"
    → Always: Classify → Route → Handle → Archive
    
    USE BOTH when:
    ✓ Workflow with AI agents as steps!
    
    Example: Email workflow
    → Classify (AI Agent) → Route → Reply (AI Agent) → Save
    
    This is the POWER of Agent Framework! 🚀
    """)


# ============================================================================
# EXAMPLE 4: Workflow Patterns
# ============================================================================

def example_4_workflow_patterns():
    """
    Common workflow patterns.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Common Workflow Patterns")
    print("="*70)
    
    print("\n📊 WORKFLOW PATTERNS:")
    print("""
    1️⃣  SEQUENTIAL (Pipeline)
        A → B → C → D
        Example: Data processing pipeline
    
    2️⃣  PARALLEL (Fan-out/Fan-in)
        A → B, C, D → E
        Example: Get opinions from 3 experts, combine
    
    3️⃣  CONDITIONAL (Branching)
        A → if condition → B
                       else → C
        Example: Spam detection routing
    
    4️⃣  ITERATIVE (Loop)
        A → B → (back to A if needed)
        Example: Write-review-revise cycle
    
    5️⃣  MIXED (Complex)
        Combination of above
        Example: Real-world business processes
    
    Agent Framework supports ALL of these! 🎉
    """)


# ============================================================================
# EXAMPLE 5: Why Workflows are Powerful
# ============================================================================

def example_5_why_workflows():
    """
    Understand the power of workflows.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Why Workflows are Powerful")
    print("="*70)
    
    print("\n💪 WORKFLOW ADVANTAGES:")
    print("""
    1️⃣  RELIABILITY
        • Defined steps = predictable
        • Same process every time
        • Less AI randomness
    
    2️⃣  COMPLEXITY HANDLING
        • Break complex task into steps
        • Each step is simple
        • Easier to debug
    
    3️⃣  PARALLEL PROCESSING
        • Run multiple steps simultaneously
        • Faster execution
        • Better resource utilization
    
    4️⃣  CONDITIONAL LOGIC
        • if/then/else routing
        • Smart decision points
        • Flexible flows
    
    5️⃣  MIXING AI + CODE
        • Some steps = AI agents
        • Some steps = your code
        • Best of both worlds!
    
    6️⃣  RESUMABLE
        • Checkpointing support
        • Can pause and resume
        • Long-running processes
    
    7️⃣  OBSERVABLE
        • See each step execute
        • Monitor progress
        • Debug easily
    """)


# ============================================================================
# EXAMPLE 6: Agent Framework's Unique Value
# ============================================================================

def example_6_unique_value():
    """
    What makes Agent Framework special.
    """
    print("\n" + "="*70)
    print("EXAMPLE 6: Agent Framework's Unique Value")
    print("="*70)
    
    print("""
    🌟 ONLY AGENT FRAMEWORK HAS:
    
    Agents          +          Workflows          =          Complete Solution
       ↓                           ↓                              ↓
    Simple chat           Complex orchestration         Everything you need!
       ↓                           ↓                              ↓
    Quick responses       Multi-step processes           Best of both!
    
    
    COMPARISON:
    
    Semantic Kernel:
    ✓ Agents ✓
    ✗ Workflows ✗   ← Missing!
    
    AutoGen:
    ✓ Agents ✓
    ✗ Workflows ✗   ← Missing!
    
    Agent Framework:
    ✓ Agents ✓
    ✓ Workflows ✓   ← Only one! 🌟
    
    
    THIS IS WHY IT'S THE FUTURE! 🚀
    
    You can:
    • Build simple chatbots (agents)
    • Build complex processes (workflows)
    • Mix agents into workflows
    • All in one framework!
    """)


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("07 - WORKFLOW BASICS")
    print("Introduction to Workflows (Unique Feature!)")
    print("="*70)
    
    example_1_core_components()
    await example_2_simple_workflow()
    example_3_workflow_vs_agent()
    example_4_workflow_patterns()
    example_5_why_workflows()
    example_6_unique_value()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ Workflows = predefined sequences of steps
    ✅ Components: Executors, Edges, Workflow
    ✅ Patterns: Sequential, Parallel, Conditional
    ✅ Agents are dynamic, Workflows are structured
    ✅ ONLY Agent Framework has workflows!
    ✅ Perfect for business processes
    
    📝 NEXT STEPS:
    ✓ Run: python 07_workflow_basics.py
    ✓ Next: 08_workflow_executors.py (create custom executors!)
    
    🌟 You're entering the ADVANCED zone!
    Workflows are what make Agent Framework powerful! 💪
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

