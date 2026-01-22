"""
================================================================================
09 - Workflow Edges
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ What are edges in workflows?
✓ Types of edges (direct, conditional, fan-out, fan-in)
✓ Building complex flows
✓ Conditional routing
✓ Switch-case patterns

CONCEPTS COVERED:
----------------
- Edge types
- Conditional logic
- Fan-out (one to many)
- Fan-in (many to one)
- Switch-case routing
- Complex graphs

TIME: 40 minutes | DIFFICULTY: ⭐⭐⭐⭐

================================================================================
"""

import asyncio


# ============================================================================
# CONCEPT 1: What are Edges?
# ============================================================================
"""
EDGES = Connections between executors

Think of executors as cities, edges as roads:
  City A ──road──→ City B

In workflows:
  Executor A ──edge──→ Executor B

Edges control:
✓ WHERE data flows
✓ WHEN data flows (conditions)
✓ HOW MANY executors get data (fan-out)
"""


# ============================================================================
# EXAMPLE 1: Direct Edge (Simplest)
# ============================================================================

def example_1_direct_edge():
    """
    Direct connection: A always goes to B.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Direct Edge")
    print("="*70)
    
    print("""
    DIRECT EDGE = Always connect
    
    [A] ────→ [B]
    
    CODE:
    
        from agent_framework import WorkflowBuilder
        
        workflow = (
            WorkflowBuilder()
            .set_start_executor(executor_a)
            .add_edge(executor_a, executor_b)  # A → B always
            .build()
        )
    
    USE WHEN:
    • Step B always follows Step A
    • No conditions needed
    • Simple sequential flow
    
    EXAMPLES:
    • Uppercase → Reverse (always do both)
    • Parse → Validate (always validate after parse)
    • Fetch → Process (always process what you fetch)
    """)


# ============================================================================
# EXAMPLE 2: Conditional Edge
# ============================================================================

def example_2_conditional_edge():
    """
    Conditional connection: A goes to B only if condition met.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Conditional Edge")
    print("="*70)
    
    print("""
    CONDITIONAL EDGE = Connect if condition is true
    
                 ┌──→ [B] (if spam)
        [A] ────┤
                 └──→ [C] (if not spam)
    
    CODE:
    
        workflow = (
            WorkflowBuilder()
            .set_start_executor(spam_detector)
            .add_edge(
                spam_detector, 
                spam_handler,
                condition=lambda result: result.is_spam  # ← Condition!
            )
            .add_edge(
                spam_detector,
                normal_handler,
                condition=lambda result: not result.is_spam
            )
            .build()
        )
    
    USE WHEN:
    • Different paths based on data
    • if/else logic needed
    • Smart routing
    
    EXAMPLES:
    • Spam detection (spam → trash, not spam → inbox)
    • Priority routing (urgent → fast lane, normal → regular)
    • Error handling (error → retry, success → continue)
    """)


# ============================================================================
# EXAMPLE 3: Fan-Out (One to Many)
# ============================================================================

def example_3_fan_out():
    """
    One executor sends to multiple executors simultaneously.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Fan-Out Edge")
    print("="*70)
    
    print("""
    FAN-OUT = One input → Multiple executors (parallel!)
    
                  ┌──→ [B]
        [A] ──────┼──→ [C]
                  └──→ [D]
    
    All three (B, C, D) process in PARALLEL!
    
    CODE:
    
        workflow = (
            WorkflowBuilder()
            .set_start_executor(dispatcher)
            .add_fan_out_edges(
                dispatcher,
                targets=[worker1, worker2, worker3]
            )
            .build()
        )
    
    USE WHEN:
    • Need multiple opinions/perspectives
    • Parallel processing for speed
    • Independent tasks that can run simultaneously
    
    EXAMPLES:
    • Get 3 expert opinions (legal, finance, technical)
    • Process different aspects (summary, translation, sentiment)
    • Distribute work (process chunks in parallel)
    
    BENEFIT: Much faster than sequential! 🚀
    """)


# ============================================================================
# EXAMPLE 4: Fan-In (Many to One)
# ============================================================================

def example_4_fan_in():
    """
    Multiple executors send to one executor (aggregation).
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Fan-In Edge")
    print("="*70)
    
    print("""
    FAN-IN = Multiple inputs → One executor (combine!)
    
        [A] ──┐
        [B] ──┼──→ [Aggregator]
        [C] ──┘
    
    Aggregator waits for ALL inputs, then combines them.
    
    CODE:
    
        workflow = (
            WorkflowBuilder()
            .add_fan_in_edges(
                sources=[worker1, worker2, worker3],
                target=aggregator
            )
            .build()
        )
    
    USE WHEN:
    • Combine multiple results
    • Wait for all parallel tasks to complete
    • Aggregate data from multiple sources
    
    EXAMPLES:
    • Combine 3 expert opinions into final decision
    • Merge translation + summary + sentiment analysis
    • Aggregate data from multiple APIs
    
    PATTERN: Fan-out → Process in parallel → Fan-in → Combine
    """)


# ============================================================================
# EXAMPLE 5: Switch-Case Pattern
# ============================================================================

def example_5_switch_case():
    """
    Route to different executors based on value (like switch/case).
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Switch-Case Pattern")
    print("="*70)
    
    print("""
    SWITCH-CASE = Route based on value
    
                  ┌──→ [High Priority Handler]
                  │
        [Router] ─┼──→ [Medium Priority Handler]
                  │
                  ├──→ [Low Priority Handler]
                  │
                  └──→ [Default Handler]
    
    CODE:
    
        workflow = (
            WorkflowBuilder()
            .set_start_executor(classifier)
            .add_switch(
                classifier,
                lambda switch: (
                    switch
                    .add_case(
                        lambda msg: msg.priority == "high",
                        high_handler
                    )
                    .add_case(
                        lambda msg: msg.priority == "medium",
                        medium_handler
                    )
                    .add_case(
                        lambda msg: msg.priority == "low",
                        low_handler
                    )
                    .set_default(default_handler)
                )
            )
            .build()
        )
    
    USE WHEN:
    • Multiple possible paths
    • Routing based on category/type
    • Cleaner than many if/else edges
    
    EXAMPLES:
    • Email routing (spam/important/archive)
    • Priority queues (high/medium/low)
    • Category handling (tech/sales/support)
    """)


# ============================================================================
# EXAMPLE 6: Complete Workflow Pattern
# ============================================================================

def example_6_complete_pattern():
    """
    A complete workflow using all edge types.
    """
    print("\n" + "="*70)
    print("EXAMPLE 6: Complete Workflow Pattern")
    print("="*70)
    
    print("""
    REAL-WORLD: Email Processing System
    
    ┌─────────────────────────────────────────────────────────┐
    │                                                         │
    │   [Receive] → [Classify] ─┬→ [Spam Handler]            │
    │                           │                             │
    │                           └→ [Important] ─┬→ [AI Reply] │
    │                                           │             │
    │                                           └→ [Human]    │
    │                                                         │
    └─────────────────────────────────────────────────────────┘
    
    EDGE TYPES USED:
    • Direct: Receive → Classify
    • Conditional: Based on classification
    • Fan-out: Important emails to both AI and Human
    
    CODE STRUCTURE:
    
        workflow = (
            WorkflowBuilder()
            .set_start_executor(receive)
            .add_edge(receive, classify)                    # Direct
            .add_edge(
                classify, spam_handler,
                condition=lambda x: x.is_spam              # Conditional
            )
            .add_edge(
                classify, important_handler,
                condition=lambda x: x.is_important
            )
            .add_fan_out_edges(
                important_handler,
                [ai_reply, human_review]                    # Fan-out
            )
            .build()
        )
    
    This workflow:
    ✓ Receives email
    ✓ Classifies it
    ✓ Routes based on classification
    ✓ Handles spam differently
    ✓ Important emails get AI + human review
    
    PRODUCTION-READY! 🚀
    """)


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("09 - WORKFLOW EDGES")
    print("Learning to connect executors")
    print("="*70)
    
    example_1_direct_edge()
    example_2_conditional_edge()
    example_3_fan_out()
    example_4_fan_in()
    example_5_switch_case()
    example_6_complete_pattern()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ Edges connect executors
    ✅ Direct edges for simple A → B
    ✅ Conditional edges for if/then logic
    ✅ Fan-out for parallel processing
    ✅ Fan-in for aggregation
    ✅ Switch-case for routing
    ✅ Can combine all patterns!
    
    📝 NEXT STEPS:
    ✓ Run: python 09_workflow_edges.py
    ✓ Next: 10_concurrent_workflows.py (parallel power!)
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

