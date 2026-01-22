"""
================================================================================
10 - Concurrent Workflows
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ What is concurrent execution?
✓ Fan-out/Fan-in patterns in detail
✓ Parallel processing benefits
✓ Aggregation strategies
✓ Performance optimization

CONCEPTS COVERED:
----------------
- Concurrent execution
- Parallel processing
- Fan-out/fan-in patterns
- Aggregation
- Performance

TIME: 45 minutes | DIFFICULTY: ⭐⭐⭐⭐

================================================================================
"""

import asyncio


# ============================================================================
# CONCEPT 1: What is Concurrent Execution?
# ============================================================================
"""
CONCURRENT = Multiple things happening at the same time!

SEQUENTIAL (Slow):
    Step A (2 sec) → Step B (2 sec) → Step C (2 sec)
    Total: 6 seconds

CONCURRENT (Fast):
    Step A (2 sec) ┐
    Step B (2 sec) ├─→ All at once!
    Step C (2 sec) ┘
    Total: 2 seconds

Benefits:
✓ Much faster!
✓ Better resource utilization
✓ Scale to many tasks
✓ Real-time processing

Perfect for:
• Getting multiple expert opinions
• Processing large datasets
• Calling multiple APIs
• Independent tasks
"""


# ============================================================================
# EXAMPLE 1: Sequential vs Concurrent
# ============================================================================

def example_1_comparison():
    """
    Compare sequential and concurrent execution.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Sequential vs Concurrent")
    print("="*70)
    
    print("""
    SCENARIO: Get 3 expert opinions on a product
    
    ═══════════════════════════════════════════════════════════
    SEQUENTIAL APPROACH (Slow):
    ═══════════════════════════════════════════════════════════
    
    [Start] → [Tech Expert] → [Business Expert] → [Legal Expert] → [Done]
              (3 seconds)     (3 seconds)          (3 seconds)
    
    Total time: 9 seconds 😴
    
    
    ═══════════════════════════════════════════════════════════
    CONCURRENT APPROACH (Fast):
    ═══════════════════════════════════════════════════════════
    
                  ┌─→ [Tech Expert] ──┐
    [Start] ──────┼─→ [Business Expert]├─→ [Combine] → [Done]
                  └─→ [Legal Expert] ──┘
                     (All 3 seconds)
    
    Total time: 3 seconds! 🚀 (3x faster!)
    
    
    SPEEDUP: 3x in this example
    With more experts: Even better speedup!
    """)


# ============================================================================
# EXAMPLE 2: Fan-Out/Fan-In Pattern
# ============================================================================

def example_2_fan_out_fan_in():
    """
    The classic concurrent pattern.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Fan-Out/Fan-In Pattern")
    print("="*70)
    
    print("""
    PATTERN: Dispatch → Process in parallel → Aggregate
    
    from agent_framework import WorkflowBuilder
    
    # Define executors
    @executor
    async def dispatcher(task: str, ctx: WorkflowContext[str]):
        '''Send task to all workers.'''
        await ctx.send_message(task)
    
    @executor
    async def worker1(task: str, ctx: WorkflowContext[str]):
        '''Process task (expert 1).'''
        result = f"Worker1: {task} → analyzed"
        await ctx.send_message(result)
    
    @executor
    async def worker2(task: str, ctx: WorkflowContext[str]):
        '''Process task (expert 2).'''
        result = f"Worker2: {task} → reviewed"
        await ctx.send_message(result)
    
    @executor
    async def worker3(task: str, ctx: WorkflowContext[str]):
        '''Process task (expert 3).'''
        result = f"Worker3: {task} → validated"
        await ctx.send_message(result)
    
    @executor
    async def aggregator(results: list[str], ctx: WorkflowContext[None, str]):
        '''Combine all results.'''
        combined = "\\n".join(results)
        await ctx.yield_output(f"Combined results:\\n{combined}")
    
    # Build workflow
    workflow = (
        WorkflowBuilder()
        .set_start_executor(dispatcher)
        .add_fan_out_edges(dispatcher, [worker1, worker2, worker3])  # Fan-out
        .add_fan_in_edges([worker1, worker2, worker3], aggregator)   # Fan-in
        .build()
    )
    
    # Run
    async for event in workflow.run_stream("Analyze product X"):
        print(event)
    
    
    WHAT HAPPENS:
    1. Dispatcher receives "Analyze product X"
    2. Sends to worker1, worker2, worker3 SIMULTANEOUSLY
    3. All 3 workers process in PARALLEL
    4. Aggregator waits for ALL 3
    5. Combines results
    6. Outputs final result
    
    This is POWERFUL! 💪
    """)


# ============================================================================
# EXAMPLE 3: Real-World Example
# ============================================================================

def example_3_real_world():
    """
    A realistic concurrent workflow.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Real-World Concurrent Workflow")
    print("="*70)
    
    print("""
    SCENARIO: Content Analysis System
    
    Input: Article text
    
    WORKFLOW:
    
                        ┌─→ [Sentiment Analyzer] ──┐
    [Article Input] ────┼─→ [Keyword Extractor] ───┼─→ [Report Generator] → [Output]
                        └─→ [Readability Checker] ─┘
    
    PARALLEL PROCESSING:
    • Sentiment analysis (takes 2 sec)
    • Keyword extraction (takes 2 sec)
    • Readability check (takes 2 sec)
    
    ALL run at same time = 2 seconds total!
    Sequential would take 6 seconds.
    
    Then Report Generator waits for all 3, combines them:
    
    {
      "sentiment": "positive",
      "keywords": ["AI", "innovation", "future"],
      "readability_score": 8.5,
      "summary": "..."
    }
    
    USE CASES:
    ✓ Content moderation (check hate speech, spam, quality in parallel)
    ✓ Document processing (extract data, classify, summarize)
    ✓ Multi-language (translate to 10 languages at once)
    ✓ Data enrichment (call multiple APIs simultaneously)
    """)


# ============================================================================
# EXAMPLE 4: Performance Benefits
# ============================================================================

def example_4_performance():
    """
    Understand performance improvements.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Performance Benefits")
    print("="*70)
    
    print("""
    📊 PERFORMANCE COMPARISON:
    
    Task: Call 5 AI agents, each takes 3 seconds
    
    ┌──────────────┬──────────────┬──────────┐
    │ Approach     │ Time         │ Speedup  │
    ├──────────────┼──────────────┼──────────┤
    │ Sequential   │ 15 seconds   │ 1x       │
    │ Concurrent   │ 3 seconds    │ 5x ⚡    │
    └──────────────┴──────────────┴──────────┘
    
    With 10 agents:
    • Sequential: 30 seconds
    • Concurrent: 3 seconds
    • Speedup: 10x! 🚀
    
    COST CONSIDERATION:
    ⚠️  More parallel calls = more API calls simultaneously
    ⚠️  Check rate limits!
    ⚠️  Monitor costs!
    
    But for many use cases, the speed is worth it!
    """)


# ============================================================================
# EXAMPLE 5: Best Practices
# ============================================================================

def example_5_best_practices():
    """
    Best practices for concurrent workflows.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Concurrent Workflow Best Practices")
    print("="*70)
    
    print("""
    💡 BEST PRACTICES:
    
    1️⃣  INDEPENDENT TASKS ONLY
        ✓ Tasks must not depend on each other
        ✗ Don't run in parallel if B needs A's result
    
    2️⃣  HANDLE PARTIAL FAILURES
        What if 1 of 5 workers fails?
        • Option 1: Fail entire workflow
        • Option 2: Continue with partial results
        • Option 3: Retry failed worker
    
    3️⃣  TIMEOUT MANAGEMENT
        • Set timeouts for each worker
        • Don't let one slow worker block everything
        • Aggregator should handle timeouts
    
    4️⃣  RESOURCE LIMITS
        • Don't fan-out to 1000 workers!
        • Respect API rate limits
        • Monitor costs
    
    5️⃣  AGGREGATION STRATEGY
        • How to combine results?
        • Voting? Averaging? Concatenating?
        • Choose based on use case
    
    6️⃣  MONITORING
        • Track which workers completed
        • Log execution times
        • Alert on failures
    """)


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("10 - CONCURRENT WORKFLOWS")
    print("Learning parallel processing")
    print("="*70)
    
    example_1_comparison()
    example_2_fan_out_fan_in()
    example_3_real_world()
    example_4_performance()
    example_5_best_practices()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ Concurrent = parallel execution
    ✅ Fan-out distributes to multiple executors
    ✅ Fan-in aggregates multiple results
    ✅ Much faster than sequential
    ✅ Perfect for independent tasks
    ✅ Need proper error handling
    
    📝 NEXT STEPS:
    ✓ Run: python 10_concurrent_workflows.py
    ✓ Next: 11_agents_in_workflows.py (combine AI + workflows!)
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

