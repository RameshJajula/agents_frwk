"""
================================================================================
08 - Workflow Executors
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ What is an Executor?
✓ Creating custom executors
✓ The @executor decorator
✓ The @handler decorator
✓ WorkflowContext usage

CONCEPTS COVERED:
----------------
- Executor class
- @executor decorator pattern
- @handler method
- WorkflowContext capabilities
- State management

TIME: 35 minutes | DIFFICULTY: ⭐⭐⭐

================================================================================
"""

import asyncio


# ============================================================================
# CONCEPT 1: What is an Executor?
# ============================================================================
"""
EXECUTOR = A processing node in a workflow

Think of executors like workers in an assembly line:
  • Each worker does ONE job
  • Receives input
  • Processes it
  • Sends output to next worker

EXECUTOR CAN BE:
1. Custom Python code (you write it)
2. AI Agent (use ChatAgent)
3. Mix of both!

Example workflow:
    [UpperCaseExecutor] → [ReverseExecutor] → [SaveExecutor]
           ↓                     ↓                   ↓
        To upper             Reverse             Save result
"""


# ============================================================================
# EXAMPLE 1: Creating an Executor (Simple Way)
# ============================================================================

def example_1_simple_executor():
    """
    The simplest way to create an executor using @executor decorator.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Simple Executor with @executor")
    print("="*70)
    
    print("""
    PATTERN 1: @executor Decorator (Simplest!)
    
    from agent_framework import executor, WorkflowContext
    
    @executor
    async def my_step(input_text: str, ctx: WorkflowContext[str]):
        '''Process the input and send to next step.'''
        
        # Do your processing
        result = input_text.upper()
        
        # Send to next executor
        await ctx.send_message(result)
    
    
    BREAKDOWN:
    
    1. @executor - Marks function as workflow executor
    2. async def - Must be async function
    3. input_text: str - Type hint for input (any type!)
    4. ctx: WorkflowContext[str] - Context + output type
    5. await ctx.send_message(result) - Send to next step
    
    
    KEY POINTS:
    ✓ Function becomes an executor
    ✓ Type hints tell workflow what to expect
    ✓ Context provides workflow capabilities
    ✓ send_message() sends to connected executors
    """)


# ============================================================================
# EXAMPLE 2: Executor with State
# ============================================================================

def example_2_executor_with_state():
    """
    Executors can maintain state between invocations.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Executor with State")
    print("="*70)
    
    print("""
    Executors can remember things!
    
    from agent_framework import executor, WorkflowContext
    
    @executor(id="counter")
    async def counter_executor(text: str, ctx: WorkflowContext[str]):
        '''Count how many times this executor was called.'''
        
        # Get current state
        state = await ctx.get_state() or {}
        count = state.get("count", 0) + 1
        
        # Update state
        await ctx.set_state({"count": count, "last_input": text})
        
        # Send message
        result = f"{text} (processed #{count})"
        await ctx.send_message(result)
    
    
    STATE MANAGEMENT:
    • await ctx.get_state() - Read executor's state
    • await ctx.set_state({...}) - Save executor's state
    • Persists across workflow executions
    • Useful for counting, caching, etc.
    
    
    USE CASES:
    ✓ Count processed items
    ✓ Cache expensive computations
    ✓ Track progress
    ✓ Remember previous results
    """)


# ============================================================================
# EXAMPLE 3: Executor Class Pattern
# ============================================================================

def example_3_executor_class():
    """
    Creating executors as classes (advanced pattern).
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Executor Class Pattern")
    print("="*70)
    
    print("""
    PATTERN 2: Executor Class (More Control)
    
    from agent_framework import Executor, WorkflowContext, handler
    
    class MyExecutor(Executor):
        '''Custom executor class.'''
        
        def __init__(self, config_value: str):
            super().__init__(id="my_executor")
            self.config = config_value
        
        @handler
        async def process(self, text: str, ctx: WorkflowContext[str]):
            '''Handle incoming messages.'''
            result = f"{text} - {self.config}"
            await ctx.send_message(result)
    
    
    WHEN TO USE CLASS PATTERN:
    ✓ Need initialization (config, resources)
    ✓ Multiple helper methods
    ✓ Complex state management
    ✓ Reusable executors
    
    WHEN TO USE @executor PATTERN:
    ✓ Simple processing
    ✓ One-off executors
    ✓ Quick prototypes
    ✓ Less code needed
    """)


# ============================================================================
# EXAMPLE 4: WorkflowContext Capabilities
# ============================================================================

def example_4_workflow_context():
    """
    What can you do with WorkflowContext?
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: WorkflowContext Capabilities")
    print("="*70)
    
    print("""
    WorkflowContext = Your interface to the workflow
    
    📦 AVAILABLE METHODS:
    
    1️⃣  MESSAGING
        await ctx.send_message(data)
        • Send data to connected executors
        
        await ctx.yield_output(data)
        • Produce final workflow output
    
    2️⃣  STATE MANAGEMENT
        state = await ctx.get_state()
        • Read executor's private state
        
        await ctx.set_state({"key": "value"})
        • Save executor's private state
    
    3️⃣  SHARED STATE
        value = await ctx.get_shared_state("key")
        • Read shared state (all executors)
        
        await ctx.set_shared_state("key", value)
        • Write shared state (all executors)
    
    4️⃣  EVENTS
        await ctx.add_event(CustomEvent(...))
        • Emit custom events for monitoring
    
    
    WHEN TO USE EACH:
    
    • send_message() → Send to next executor
    • yield_output() → Produce final result
    • get/set_state() → Executor's private data
    • get/set_shared_state() → Share data between executors
    • add_event() → Logging, monitoring
    """)


# ============================================================================
# EXAMPLE 5: Complete Executor Example
# ============================================================================

def example_5_complete_example():
    """
    A complete, production-ready executor.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Complete Production Executor")
    print("="*70)
    
    print("""
    from agent_framework import executor, WorkflowContext
    
    @executor(id="email_processor")
    async def process_email(
        email_text: str,
        ctx: WorkflowContext[dict]
    ):
        '''Process incoming email with state and shared data.'''
        
        # 1. Get executor state (how many processed)
        state = await ctx.get_state() or {}
        count = state.get("processed_count", 0) + 1
        
        # 2. Process the email
        is_urgent = "URGENT" in email_text.upper()
        category = "urgent" if is_urgent else "normal"
        
        # 3. Store in shared state (other executors can access)
        email_id = f"email_{count}"
        await ctx.set_shared_state(email_id, {
            "text": email_text,
            "category": category,
            "processed_at": "2024-01-01"
        })
        
        # 4. Update executor state
        await ctx.set_state({
            "processed_count": count,
            "last_category": category
        })
        
        # 5. Send to next executor
        await ctx.send_message({
            "email_id": email_id,
            "category": category,
            "is_urgent": is_urgent
        })
    
    
    This executor:
    ✓ Processes emails
    ✓ Tracks count (private state)
    ✓ Stores email data (shared state)
    ✓ Categorizes urgency
    ✓ Sends structured data to next step
    
    Production-ready pattern! 🚀
    """)


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("08 - WORKFLOW EXECUTORS")
    print("Learning to create processing nodes")
    print("="*70)
    
    example_1_simple_executor()
    example_2_executor_with_state()
    example_3_executor_class()
    example_4_workflow_context()
    example_5_complete_example()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ Executors = processing nodes in workflow
    ✅ @executor decorator for simple executors
    ✅ Executor class for complex ones
    ✅ WorkflowContext provides capabilities
    ✅ send_message() sends to next step
    ✅ yield_output() produces final output
    ✅ State management for persistence
    
    📝 NEXT STEPS:
    ✓ Run: python 08_workflow_executors.py
    ✓ Next: 09_workflow_edges.py (connect executors!)
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

