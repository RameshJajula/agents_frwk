"""
================================================================================
12 - Production Workflows
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ Production-ready patterns
✓ Checkpointing and resumption
✓ Error handling in workflows
✓ Shared state management
✓ Monitoring and observability
✓ Best practices for deployment

CONCEPTS COVERED:
----------------
- Checkpointing
- State persistence
- Error handling
- Event streaming
- Production patterns
- Deployment strategies

TIME: 60 minutes | DIFFICULTY: ⭐⭐⭐⭐⭐

🎓 FINAL LESSON - PRODUCTION MASTERY! 🎓

================================================================================
"""

import asyncio


# ============================================================================
# CONCEPT 1: Checkpointing (Resume Long Workflows)
# ============================================================================

def example_1_checkpointing():
    """
    Save and resume workflow state.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Checkpointing")
    print("="*70)
    
    print("""
    CHECKPOINTING = Save workflow state to resume later
    
    WHY?
    • Workflows can be long-running (hours, days!)
    • Server might restart
    • Want to pause and resume
    • Recover from failures
    
    EXAMPLE: Document Processing Workflow (100 documents)
    
    Without checkpointing:
        Process 50 docs → Server crash → Start over from 0 😢
    
    With checkpointing:
        Process 50 docs → Save checkpoint → Server crash →
        Resume from checkpoint → Continue from doc 51! ✓
    
    CODE:
    
        from agent_framework import WorkflowBuilder, CheckpointStorage
        
        # Build workflow with checkpointing
        workflow = (
            WorkflowBuilder()
            .set_start_executor(executor_a)
            .add_edge(executor_a, executor_b)
            .enable_checkpointing()  # ← Enable checkpointing!
            .build()
        )
        
        # Run with checkpoint storage
        checkpoint_storage = MyCheckpointStorage()
        
        async for event in workflow.run_stream(
            input_data,
            checkpoint_storage=checkpoint_storage
        ):
            # Checkpoints saved automatically!
            print(event)
        
        # Later... resume from last checkpoint
        async for event in workflow.run_stream_from_checkpoint(
            checkpoint_id="last_checkpoint_id",
            checkpoint_storage=checkpoint_storage
        ):
            # Continues where it left off!
            print(event)
    
    USE CASES:
    ✓ Long-running processes
    ✓ Batch jobs
    ✓ Data migrations
    ✓ Multi-hour workflows
    """)


# ============================================================================
# CONCEPT 2: Shared State Management
# ============================================================================

def example_2_shared_state():
    """
    Share data between executors.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Shared State Management")
    print("="*70)
    
    print("""
    SHARED STATE = Data accessible by ALL executors
    
    USE CASE: Email processing with large email body
    
    Problem:
        [Store Email] → [Classify] → [Reply] → [Archive]
        If we pass full email through workflow → duplicated data!
    
    Solution:
        [Store in State] → [Pass ID] → [Read from State]
        Much lighter! Reference instead of copy.
    
    CODE:
    
        @executor
        async def store_email(email: str, ctx: WorkflowContext[str]):
            # Store email content once
            email_id = "email_123"
            await ctx.set_shared_state(f"email:{email_id}", email)
            
            # Pass just the ID
            await ctx.send_message(email_id)
        
        @executor
        async def classify(email_id: str, ctx: WorkflowContext[dict]):
            # Retrieve email from shared state
            email_text = await ctx.get_shared_state(f"email:{email_id}")
            
            # Classify it
            is_spam = "spam" in email_text.lower()
            
            await ctx.send_message({
                "email_id": email_id,
                "is_spam": is_spam
            })
    
    BENEFITS:
    ✓ Avoid data duplication
    ✓ Share large objects efficiently
    ✓ Global workflow state
    ✓ Executor communication
    
    PATTERNS:
    • Store-once, reference-many
    • Cached results
    • Configuration sharing
    • Cross-executor data
    """)


# ============================================================================
# CONCEPT 3: Error Handling
# ============================================================================

def example_3_error_handling():
    """
    Robust error handling in production.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Error Handling")
    print("="*70)
    
    print("""
    PRODUCTION ERROR HANDLING:
    
    1️⃣  EXECUTOR-LEVEL ERRORS
    
        @executor
        async def safe_executor(data: str, ctx: WorkflowContext[str]):
            try:
                result = risky_operation(data)
                await ctx.send_message(result)
            except ValueError as e:
                # Handle specific error
                await ctx.send_message(f"Error: {e}")
            except Exception as e:
                # Handle any error
                await ctx.yield_output(f"Failed: {e}")
    
    2️⃣  WORKFLOW-LEVEL MONITORING
    
        async for event in workflow.run_stream(data):
            if isinstance(event, WorkflowErrorEvent):
                # Workflow error occurred
                log_error(event.exception)
                alert_team()
            elif isinstance(event, WorkflowOutputEvent):
                # Success!
                process_output(event.data)
    
    3️⃣  RETRY LOGIC
    
        @executor
        async def retry_executor(data: str, ctx: WorkflowContext[str]):
            max_retries = 3
            
            for attempt in range(max_retries):
                try:
                    result = await call_external_api(data)
                    await ctx.send_message(result)
                    return
                except APIError:
                    if attempt == max_retries - 1:
                        raise
                    await asyncio.sleep(2 ** attempt)  # Exponential backoff
    
    4️⃣  FALLBACK EXECUTORS
    
        workflow = (
            WorkflowBuilder()
            .add_edge(ai_agent, success_handler, condition=lambda x: x.success)
            .add_edge(ai_agent, fallback_handler, condition=lambda x: not x.success)
            .build()
        )
    
    BEST PRACTICES:
    ✓ Try/catch in executors
    ✓ Log all errors
    ✓ Retry transient failures
    ✓ Have fallback paths
    ✓ Monitor workflow events
    ✓ Alert on failures
    """)


# ============================================================================
# CONCEPT 4: Event Streaming for Observability
# ============================================================================

def example_4_event_streaming():
    """
    Monitor workflow execution in real-time.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Event Streaming & Observability")
    print("="*70)
    
    print("""
    Workflows emit EVENTS as they run!
    
    EVENT TYPES:
    
    1️⃣  ExecutorInvokeEvent
        • Executor is starting
        • Monitor which step is running
    
    2️⃣  ExecutorCompleteEvent
        • Executor finished
        • See the output
    
    3️⃣  WorkflowOutputEvent
        • Final output produced
        • Workflow complete!
    
    4️⃣  WorkflowErrorEvent
        • Error occurred
        • Exception details
    
    5️⃣  AgentRunUpdateEvent (if using agents)
        • Agent streaming response
        • Real-time AI output
    
    CODE:
    
        from agent_framework import (
            ExecutorInvokeEvent,
            ExecutorCompleteEvent,
            WorkflowOutputEvent,
            WorkflowErrorEvent
        )
        
        async for event in workflow.run_stream(input_data):
            match event:
                case ExecutorInvokeEvent():
                    print(f"Starting: {event.executor_id}")
                
                case ExecutorCompleteEvent():
                    print(f"Completed: {event.executor_id}")
                    print(f"Output: {event.data}")
                
                case WorkflowOutputEvent():
                    print(f"Final result: {event.data}")
                    return
                
                case WorkflowErrorEvent():
                    print(f"Error: {event.exception}")
                    return
    
    BENEFITS:
    ✓ Real-time monitoring
    ✓ Debug workflows
    ✓ Track progress
    ✓ Log execution
    ✓ Performance metrics
    
    PRODUCTION:
    • Send events to monitoring system
    • Track SLAs
    • Alert on errors
    • Measure step duration
    """)


# ============================================================================
# CONCEPT 5: Production Best Practices
# ============================================================================

def example_5_best_practices():
    """
    Best practices for production workflows.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Production Best Practices")
    print("="*70)
    
    print("""
    💡 PRODUCTION CHECKLIST:
    
    1️⃣  ERROR HANDLING
        ✓ Try/catch in all executors
        ✓ Retry transient failures
        ✓ Fallback paths
        ✓ Alert on errors
    
    2️⃣  MONITORING
        ✓ Log all events
        ✓ Track step duration
        ✓ Monitor success rates
        ✓ Dashboard for visibility
    
    3️⃣  STATE MANAGEMENT
        ✓ Use shared state wisely
        ✓ Clean up old state
        ✓ Limit state size
        ✓ Checkpoint long workflows
    
    4️⃣  PERFORMANCE
        ✓ Use concurrent patterns where possible
        ✓ Optimize expensive operations
        ✓ Cache when appropriate
        ✓ Monitor latency
    
    5️⃣  TESTING
        ✓ Unit test each executor
        ✓ Integration test workflows
        ✓ Test error paths
        ✓ Load testing
    
    6️⃣  DEPLOYMENT
        ✓ Environment-specific config
        ✓ Secrets management
        ✓ Gradual rollout
        ✓ Rollback plan
    
    7️⃣  COST MANAGEMENT
        ✓ Monitor API calls
        ✓ Rate limiting
        ✓ Batch where possible
        ✓ Track spending
    
    8️⃣  SECURITY
        ✓ Validate inputs
        ✓ Sanitize outputs
        ✓ Audit logging
        ✓ Access control
    """)


# ============================================================================
# EXAMPLE 6: Complete Production Pattern
# ============================================================================

def example_6_production_pattern():
    """
    A complete production-ready workflow.
    """
    print("\n" + "="*70)
    print("EXAMPLE 6: Complete Production Pattern")
    print("="*70)
    
    print("""
    FULL PRODUCTION WORKFLOW PATTERN:
    
    from agent_framework import (
        executor, WorkflowBuilder, WorkflowContext,
        ExecutorCompleteEvent, WorkflowErrorEvent
    )
    import logging
    
    # Setup logging
    logger = logging.getLogger(__name__)
    
    # Executors with error handling
    @executor(id="validate_input")
    async def validate(data: dict, ctx: WorkflowContext[dict]):
        try:
            # Validate input
            if not data.get("email"):
                raise ValueError("Email required")
            
            # Log
            logger.info(f"Validated: {data}")
            
            # Continue
            await ctx.send_message(data)
            
        except Exception as e:
            logger.error(f"Validation failed: {e}")
            await ctx.yield_output({"error": str(e)})
    
    @executor(id="process")
    async def process(data: dict, ctx: WorkflowContext[dict]):
        try:
            # Process with retry
            for attempt in range(3):
                try:
                    result = await external_api_call(data)
                    break
                except APIError:
                    if attempt == 2:
                        raise
                    await asyncio.sleep(2 ** attempt)
            
            # Save state
            await ctx.set_shared_state("last_result", result)
            
            await ctx.send_message(result)
            
        except Exception as e:
            logger.error(f"Processing failed: {e}")
            raise
    
    @executor(id="finalize")
    async def finalize(result: dict, ctx: WorkflowContext[None, dict]):
        # Final output
        await ctx.yield_output({
            "success": True,
            "result": result
        })
    
    # Build workflow
    workflow = (
        WorkflowBuilder()
        .set_start_executor(validate)
        .add_edge(validate, process)
        .add_edge(process, finalize)
        .enable_checkpointing()  # For long runs
        .build()
    )
    
    # Run with monitoring
    async def run_production_workflow(input_data):
        try:
            async for event in workflow.run_stream(input_data):
                # Log all events
                logger.info(f"Event: {type(event).__name__}")
                
                # Monitor
                if isinstance(event, ExecutorCompleteEvent):
                    track_metric("executor_success", event.executor_id)
                
                elif isinstance(event, WorkflowErrorEvent):
                    alert("Workflow failed", event.exception)
                    raise event.exception
                
                elif isinstance(event, WorkflowOutputEvent):
                    return event.data
        
        except Exception as e:
            logger.error(f"Workflow error: {e}")
            # Handle error appropriately
            raise
    
    This is PRODUCTION-READY! ✅
    """)


# ============================================================================
# EXAMPLE 7: Deployment Strategies
# ============================================================================

def example_7_deployment():
    """
    How to deploy workflows to production.
    """
    print("\n" + "="*70)
    print("EXAMPLE 7: Deployment Strategies")
    print("="*70)
    
    print("""
    🚀 DEPLOYMENT OPTIONS:
    
    1️⃣  AZURE FUNCTIONS
        • Serverless execution
        • Auto-scaling
        • Pay per execution
        • Good for: Event-driven workflows
    
    2️⃣  AZURE CONTAINER APPS
        • Container-based
        • Full control
        • Good for: Complex workflows
    
    3️⃣  KUBERNETES
        • Maximum control
        • Advanced orchestration
        • Good for: Large scale
    
    4️⃣  AZURE APP SERVICE
        • Simple deployment
        • Always-on
        • Good for: Web-triggered workflows
    
    RECOMMENDED FOR WORKFLOWS:
    👉 Azure Container Apps or Kubernetes
    
    WHY?
    • Long-running workflows
    • State management
    • Checkpointing support
    • Resource control
    """)


# ============================================================================
# EXAMPLE 8: Complete Production System
# ============================================================================

def example_8_complete_system():
    """
    A complete production system architecture.
    """
    print("\n" + "="*70)
    print("EXAMPLE 8: Complete Production System")
    print("="*70)
    
    print("""
    🏗️  PRODUCTION ARCHITECTURE:
    
    ┌────────────────────────────────────────────────────────┐
    │                    API Gateway                         │
    │            (Receives workflow requests)                │
    └────────────────┬───────────────────────────────────────┘
                     ↓
    ┌────────────────────────────────────────────────────────┐
    │                 Workflow Engine                        │
    │  • WorkflowBuilder                                     │
    │  • Executors (AI agents + custom code)                 │
    │  • Event streaming                                     │
    └──┬─────────┬──────────┬─────────────┬─────────────────┘
       ↓         ↓          ↓             ↓
    [State]  [Checkpoints] [Logs]    [Metrics]
       ↓         ↓          ↓             ↓
    Redis   Blob Storage  AppInsights  Prometheus
    
    COMPONENTS:
    
    1. API Gateway
       • Receives requests
       • Validates input
       • Triggers workflows
    
    2. Workflow Engine
       • Executes workflows
       • Manages state
       • Emits events
    
    3. State Storage (Redis)
       • Shared state
       • Fast access
       • Distributed
    
    4. Checkpoint Storage (Blob)
       • Workflow snapshots
       • Resume capability
       • Long-term storage
    
    5. Logging (Application Insights)
       • All events
       • Errors
       • Debugging
    
    6. Metrics (Prometheus/Grafana)
       • Performance
       • Success rates
       • Dashboards
    
    MONITORING DASHBOARD SHOWS:
    ✓ Active workflows
    ✓ Completed vs failed
    ✓ Average duration per step
    ✓ Error rates
    ✓ Cost per workflow
    
    Enterprise-grade! 🏢
    """)


# ============================================================================
# EXAMPLE 9: Complete Mastery Summary
# ============================================================================

def example_9_mastery_summary():
    """
    You've mastered Agent Framework!
    """
    print("\n" + "="*70)
    print("EXAMPLE 9: Mastery Summary")
    print("="*70)
    
    print("""
    🎓 YOU'VE MASTERED AGENT FRAMEWORK!
    
    PART 1: AGENTS (Lessons 01-06)
    ✅ ChatAgent basics
    ✅ Running and streaming
    ✅ Function tools
    ✅ Multi-turn conversations
    ✅ Structured output
    
    PART 2: WORKFLOWS (Lessons 07-12)
    ✅ Workflow concepts
    ✅ Creating executors
    ✅ Edge types and patterns
    ✅ Concurrent processing
    ✅ Agents in workflows
    ✅ Production patterns
    
    YOU CAN NOW:
    ✓ Build simple chatbots (agents)
    ✓ Build complex processes (workflows)
    ✓ Mix AI and code perfectly
    ✓ Handle errors robustly
    ✓ Deploy to production
    ✓ Monitor and optimize
    
    YOU HAVE THE FULL PICTURE:
    
    AutoGen → Research, experimentation
    Semantic Kernel → Production agents
    Agent Framework → Agents + Workflows! 🌟
    
    NEXT:
    • Build your own agents
    • Create custom workflows
    • Deploy to Azure
    • Share your creations!
    
    🎉 CONGRATULATIONS! 🎉
    You've completed all 12 lessons!
    """)


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("12 - PRODUCTION WORKFLOWS")
    print("Final lesson - Production mastery!")
    print("="*70)
    
    example_1_checkpointing()
    example_2_shared_state()
    example_3_error_handling()
    example_4_event_streaming()
    example_5_best_practices()
    example_7_deployment()
    example_8_complete_system()
    example_9_mastery_summary()
    
    # Final Summary
    print("\n" + "="*70)
    print("🎓 FINAL SUMMARY - YOU DID IT!")
    print("="*70)
    print("""
    ✅ Checkpointing for long workflows
    ✅ Shared state management
    ✅ Production error handling
    ✅ Event streaming for monitoring
    ✅ Deployment strategies
    ✅ Complete system architecture
    
    🏆 YOU'RE NOW AN AGENT FRAMEWORK EXPERT!
    
    📝 WHAT'S NEXT:
    ✓ Review all 12 lessons
    ✓ Run: python 12_production_workflows.py
    ✓ Build your own AI applications!
    ✓ Share your knowledge!
    
    🌟 THANK YOU FOR LEARNING! 🌟
    
    You now have complete mastery of:
    • Semantic Kernel (Kernel/ folder)
    • AutoGen (AutoGen/ folder)
    • Agent Framework (AgentFramework/ folder)
    
    All three Microsoft AI frameworks! 🎉
    
    Happy building! 🚀
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

