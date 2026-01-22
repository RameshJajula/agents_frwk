"""
================================================================================
11 - Agents in Workflows
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ Using AI agents as executors
✓ Mixing agents and custom code
✓ Multi-agent orchestration with workflows
✓ Agent collaboration patterns
✓ Real-world multi-agent systems

CONCEPTS COVERED:
----------------
- AgentExecutor
- Agents in workflow graphs
- Multi-agent workflows
- Mixing AI and code
- Production patterns

TIME: 50 minutes | DIFFICULTY: ⭐⭐⭐⭐

🌟 THIS IS WHERE IT ALL COMES TOGETHER! 🌟

================================================================================
"""

import asyncio


# ============================================================================
# CONCEPT 1: Agents as Executors
# ============================================================================
"""
AGENTS CAN BE EXECUTORS!

Remember:
  Executor = Processing node in workflow
  Agent = AI-powered processor

You can use agents as executors:
  [Custom Code] → [AI Agent] → [Custom Code] → [AI Agent]
       ↓              ↓              ↓              ↓
  Parse data    Analyze it    Transform    Generate report

Mix and match:
✓ Custom executors for deterministic tasks
✓ AI agents for smart tasks
✓ Best tool for each job!

This is the POWER of Agent Framework! 🚀
"""


# ============================================================================
# EXAMPLE 1: Simple Agent in Workflow
# ============================================================================

def example_1_agent_executor():
    """
    Using an agent as an executor in a workflow.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Agent as Executor")
    print("="*70)
    
    print("""
    PATTERN: Mix code and AI
    
    [Parse Text] → [AI Summary Agent] → [Save Result]
      (code)            (AI)                (code)
    
    CODE:
    
        from agent_framework import executor, WorkflowBuilder, WorkflowContext
        from agent_framework.azure import AzureOpenAIChatClient
        from azure.identity import AzureCliCredential
        
        # Custom executor (code)
        @executor
        async def parse_text(text: str, ctx: WorkflowContext[str]):
            clean_text = text.strip().lower()
            await ctx.send_message(clean_text)
        
        # AI Agent
        async with AzureCliCredential() as cred:
            agent = AzureOpenAIChatClient(
                credential=cred
            ).create_agent(
                instructions="Summarize text in one sentence."
            )
        
        # Custom executor (code)
        @executor
        async def save_result(summary: str, ctx: WorkflowContext[None, str]):
            # Save to database (simulated)
            print(f"Saved: {summary}")
            await ctx.yield_output(summary)
        
        # Build workflow
        workflow = (
            WorkflowBuilder()
            .set_start_executor(parse_text)
            .add_edge(parse_text, agent)       # Code → AI
            .add_edge(agent, save_result)      # AI → Code
            .build()
        )
    
    This workflow:
    1. parse_text cleans input (deterministic code)
    2. agent summarizes (AI intelligence)
    3. save_result persists (deterministic code)
    
    Perfect mix! 🎯
    """)


# ============================================================================
# EXAMPLE 2: Multi-Agent Workflow
# ============================================================================

def example_2_multi_agent():
    """
    Multiple AI agents collaborating in a workflow.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Multi-Agent Workflow")
    print("="*70)
    
    print("""
    PATTERN: Multiple agents, orchestrated by workflow
    
    SCENARIO: Content Creation Pipeline
    
    [Research Agent] → [Writer Agent] → [Reviewer Agent] → [Output]
          ↓                    ↓                 ↓
    Research facts      Write article     Review quality
    
    CODE:
    
        # Create specialized agents
        researcher = chat_client.create_agent(
            instructions="You are a researcher. Gather facts."
        )
        
        writer = chat_client.create_agent(
            instructions="You are a writer. Create engaging content."
        )
        
        reviewer = chat_client.create_agent(
            instructions="You are a reviewer. Check quality."
        )
        
        # Build workflow
        workflow = (
            WorkflowBuilder()
            .set_start_executor(researcher)
            .add_edge(researcher, writer)
            .add_edge(writer, reviewer)
            .build()
        )
    
    Each agent:
    • Has specific expertise
    • Focused on one task
    • Works sequentially
    
    Workflow ensures:
    • Steps happen in order
    • Output of one feeds next
    • Predictable process
    """)


# ============================================================================
# EXAMPLE 3: Concurrent Multi-Agent
# ============================================================================

def example_3_concurrent_agents():
    """
    Multiple agents running in parallel!
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Concurrent Multi-Agent (Powerful!)")
    print("="*70)
    
    print("""
    PATTERN: Get multiple AI opinions simultaneously
    
    SCENARIO: Product Review System
    
                      ┌─→ [Technical Agent] ──┐
    [Product Info] ───┼─→ [UX Agent] ─────────┼─→ [Combine Reviews] → [Final Report]
                      └─→ [Security Agent] ───┘
    
    All 3 agents analyze the product AT THE SAME TIME!
    
    CODE:
    
        # Create specialist agents
        tech_agent = chat_client.create_agent(
            instructions="Analyze technical specifications."
        )
        
        ux_agent = chat_client.create_agent(
            instructions="Analyze user experience."
        )
        
        security_agent = chat_client.create_agent(
            instructions="Analyze security aspects."
        )
        
        # Aggregator executor
        @executor
        async def combine_reviews(reviews: list, ctx: WorkflowContext[None, str]):
            combined = "\\n\\n".join([r.text for r in reviews])
            await ctx.yield_output(f"Final Report:\\n{combined}")
        
        # Build concurrent workflow
        workflow = (
            WorkflowBuilder()
            .set_start_executor(dispatcher)
            .add_fan_out_edges(dispatcher, [tech_agent, ux_agent, security_agent])
            .add_fan_in_edges([tech_agent, ux_agent, security_agent], combine_reviews)
            .build()
        )
    
    BENEFITS:
    ✓ 3 expert opinions
    ✓ All processed simultaneously
    ✓ Combined into comprehensive report
    ✓ Much faster than sequential
    
    This is MULTI-AGENT ORCHESTRATION! 🌟
    """)


# ============================================================================
# EXAMPLE 4: Conditional Agent Routing
# ============================================================================

def example_4_conditional_routing():
    """
    Route to different agents based on conditions.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Conditional Agent Routing")
    print("="*70)
    
    print("""
    PATTERN: Smart routing to specialized agents
    
    SCENARIO: Customer Support System
    
                    ┌─→ [Tech Support Agent] (if technical)
    [Classify] ─────┼─→ [Billing Agent] (if billing)
                    └─→ [General Support Agent] (otherwise)
    
    CODE:
    
        # Classifier
        classify_agent = chat_client.create_agent(
            instructions="Classify customer issue as: technical, billing, or general"
        )
        
        # Specialized agents
        tech_agent = chat_client.create_agent(
            instructions="Handle technical support issues"
        )
        
        billing_agent = chat_client.create_agent(
            instructions="Handle billing inquiries"
        )
        
        general_agent = chat_client.create_agent(
            instructions="Handle general questions"
        )
        
        # Build workflow with conditional routing
        workflow = (
            WorkflowBuilder()
            .set_start_executor(classify_agent)
            .add_edge(
                classify_agent, tech_agent,
                condition=lambda r: "technical" in r.text.lower()
            )
            .add_edge(
                classify_agent, billing_agent,
                condition=lambda r: "billing" in r.text.lower()
            )
            .add_edge(
                classify_agent, general_agent,
                condition=lambda r: "technical" not in r.text.lower() 
                                   and "billing" not in r.text.lower()
            )
            .build()
        )
    
    WORKFLOW:
    1. Classify agent determines issue type
    2. Routes to appropriate specialist
    3. Specialist handles the issue
    
    Efficient and intelligent! 🎯
    """)


# ============================================================================
# EXAMPLE 5: Why This is Better Than AutoGen/SK
# ============================================================================

def example_5_why_better():
    """
    Understand Agent Framework's advantage.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Why Agent Framework Workflows Win")
    print("="*70)
    
    print("""
    🏆 AGENT FRAMEWORK ADVANTAGE:
    
    AUTOGEN Multi-Agent:
    • Agents talk to each other
    • Flexible but unpredictable
    • Hard to control exact flow
    • Great for research
    
    SEMANTIC KERNEL Multi-Agent:
    • AgentGroupChat with strategies
    • More structured than AutoGen
    • Good for production
    • But no workflows!
    
    AGENT FRAMEWORK Workflows:
    • DEFINED flow with agents as nodes
    • Predictable AND intelligent
    • Mix AI and code perfectly
    • Sequential, parallel, conditional
    • Checkpointing for long processes
    • Best of ALL worlds! 🌟
    
    
    EXAMPLE: Content Pipeline
    
    With AutoGen:
        Agents chat → unpredictable order
    
    With Semantic Kernel:
        AgentGroupChat → some control
    
    With Agent Framework Workflows:
        Research Agent → Writer Agent → Reviewer Agent
        (Guaranteed order, parallel possible, checkpoints available)
    
    
    Agent Framework gives you CONTROL + INTELLIGENCE! 💪
    """)


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("11 - AGENTS IN WORKFLOWS")
    print("Learning multi-agent orchestration")
    print("="*70)
    
    example_1_agent_executor()
    example_2_multi_agent()
    example_3_concurrent_agents()
    example_4_conditional_routing()
    example_5_why_better()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ Agents can be workflow executors
    ✅ Mix AI agents and custom code
    ✅ Multi-agent workflows with defined flow
    ✅ Parallel multi-agent processing
    ✅ Conditional routing to specialists
    ✅ Agent Framework > AutoGen/SK for orchestration
    
    📝 NEXT STEPS:
    ✓ Run: python 11_agents_in_workflows.py
    ✓ Next: 12_production_workflows.py (final lesson!)
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

