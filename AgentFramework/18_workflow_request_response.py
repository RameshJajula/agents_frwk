"""
================================================================================
18 - Workflow Request/Response (BONUS Advanced Topic)
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ External integration with workflows
✓ Request/Response pattern
✓ Human-in-the-loop for workflows
✓ RequestInfoExecutor
✓ Pausing and resuming workflows

CONCEPTS COVERED:
----------------
- RequestInfoExecutor
- RequestInfoEvent
- External requests
- Human-in-the-loop workflows
- Pausable workflows

TIME: 45 minutes | DIFFICULTY: ⭐⭐⭐⭐⭐

🔌 WORKFLOWS THAT INTERACT WITH OUTSIDE WORLD! 🔌

================================================================================
"""

import asyncio


# ============================================================================
# CONCEPT 1: Why Request/Response?
# ============================================================================
"""
REQUEST/RESPONSE = Workflows can ask for external input!

NORMAL WORKFLOW (Fully Automated):
    [Step A] → [Step B] → [Step C] → Done
    
WORKFLOW WITH REQUEST/RESPONSE:
    [Step A] → [Request Input] ⏸️ PAUSE
                    ↓
              Wait for human/API
                    ↓
              [Response Received] → [Step B] → Done

USE CASES:
✓ Human approval mid-workflow
✓ External API calls
✓ User input needed
✓ Dynamic data from outside
✓ Interactive workflows

This makes workflows INTERACTIVE! 🎯
"""


# ============================================================================
# EXAMPLE 1: RequestInfoExecutor
# ============================================================================

def example_1_request_executor():
    """
    Understanding RequestInfoExecutor.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: RequestInfoExecutor")
    print("="*70)
    
    print("""
    RequestInfoExecutor = Special executor that requests external info
    
    PATTERN:
    
        from agent_framework import RequestInfoExecutor
        
        # Create request executor
        request_executor = RequestInfoExecutor(id="get_user_input")
        
        # Add to workflow
        workflow = (
            WorkflowBuilder()
            .set_start_executor(processor)
            .add_edge(processor, request_executor)  # → Request
            .add_edge(request_executor, finalizer) # → Continue after response
            .build()
        )
        
        # Run
        async for event in workflow.run_stream(data):
            if isinstance(event, RequestInfoEvent):
                # Workflow is asking for input!
                user_input = get_input_somehow()
                
                # Send response back
                await workflow.send_responses_streaming([{
                    "request_id": event.request_id,
                    "response": user_input
                }])
    
    WORKFLOW FLOW:
    1. Processor executes
    2. Sends message to RequestInfoExecutor
    3. RequestInfoExecutor emits RequestInfoEvent
    4. Workflow PAUSES ⏸️
    5. External system provides response
    6. Workflow RESUMES ▶️
    7. Finalizer receives response
    8. Workflow completes
    
    The workflow waits for external input! 🎯
    """)


# ============================================================================
# EXAMPLE 2: Human-in-the-Loop Workflow
# ============================================================================

def example_2_human_in_loop():
    """
    Human approval within a workflow.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Human-in-the-Loop Workflow")
    print("="*70)
    
    print("""
    SCENARIO: Content Publication Workflow
    
    [Draft] → [AI Review] → [Request Human Approval] → [Publish]
                                      ↓ PAUSE
                                  Human reviews
                                      ↓
                              Approve or Reject?
    
    CODE:
    
        from agent_framework import executor, RequestInfoExecutor
        from pydantic import BaseModel
        
        class ApprovalRequest(BaseModel):
            content: str
            request_type: str = "approval"
        
        @executor
        async def create_draft(topic: str, ctx):
            draft = f"Article about {topic}"
            await ctx.send_message(draft)
        
        @executor
        async def ai_review(draft: str, ctx):
            reviewed = f"{draft} (reviewed)"
            # Send to request executor for human approval
            await ctx.send_message(ApprovalRequest(content=reviewed))
        
        # Human approval point
        request_executor = RequestInfoExecutor(id="approval")
        
        @executor
        async def publish(response, ctx):
            if response.approved:
                await ctx.yield_output(f"Published: {response.content}")
            else:
                await ctx.yield_output("Publication cancelled")
        
        # Build workflow
        workflow = (
            WorkflowBuilder()
            .set_start_executor(create_draft)
            .add_edge(create_draft, ai_review)
            .add_edge(ai_review, request_executor)
            .add_edge(request_executor, publish)
            .build()
        )
        
        # Run with human interaction
        async for event in workflow.run_stream("AI Ethics"):
            if isinstance(event, RequestInfoEvent):
                # Show to human
                print(f"Approve: {event.data.content}?")
                approved = input("y/n: ") == "y"
                
                # Send response
                await workflow.send_responses_streaming([{
                    "request_id": event.request_id,
                    "response": {"approved": approved, "content": event.data.content}
                }])
    
    WORKFLOW PAUSES FOR HUMAN! 👤
    """)


# ============================================================================
# EXAMPLE 3: API Integration
# ============================================================================

def example_3_api_integration():
    """
    Workflows calling external APIs.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: External API Integration")
    print("="*70)
    
    print("""
    SCENARIO: Data Enrichment Workflow
    
    [Process Data] → [Request from External API] → [Enrich Results]
                            ↓ PAUSE
                      Call external API
                            ↓
                      Response received
    
    USE CASES:
    ✓ Call pricing API
    ✓ Verify with external system
    ✓ Get real-time data
    ✓ Validate with third-party service
    
    PATTERN:
    
        @executor
        async def process_order(order: dict, ctx):
            # Send request for external pricing
            await ctx.send_message({
                "type": "pricing_request",
                "product_id": order["product_id"],
                "quantity": order["quantity"]
            })
        
        request_executor = RequestInfoExecutor(id="pricing_api")
        
        @executor
        async def finalize(response: dict, ctx):
            price = response["price"]
            await ctx.yield_output(f"Total: ${price}")
        
        # In your application:
        async for event in workflow.run_stream(order_data):
            if isinstance(event, RequestInfoEvent):
                # Call external API
                api_response = await call_pricing_api(event.data)
                
                # Send back to workflow
                await workflow.send_responses_streaming([{
                    "request_id": event.request_id,
                    "response": api_response
                }])
    
    Workflow integrates with ANY external system! 🔌
    """)


# ============================================================================
# EXAMPLE 4: Benefits and Use Cases
# ============================================================================

def example_4_benefits():
    """
    Why request/response is powerful.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Request/Response Benefits")
    print("="*70)
    
    print("""
    💡 WHY USE REQUEST/RESPONSE?
    
    1️⃣  HUMAN-IN-THE-LOOP
        • Workflow can ask for approval
        • Human reviews and decides
        • Workflow continues based on decision
    
    2️⃣  EXTERNAL INTEGRATION
        • Call third-party APIs
        • Integrate with existing systems
        • Real-time data from outside
    
    3️⃣  PAUSABLE WORKFLOWS
        • Workflow can pause for hours/days
        • Wait for external event
        • Resume when ready
    
    4️⃣  INTERACTIVE APPLICATIONS
        • User provides input mid-flow
        • Dynamic workflows
        • Conversational workflows
    
    5️⃣  ASYNCHRONOUS OPERATIONS
        • Trigger long-running process
        • Workflow waits
        • Continues when complete
    
    
    REAL-WORLD EXAMPLES:
    
    • E-commerce: Order → Payment (wait for payment) → Ship
    • HR: Application → Background Check (wait) → Decision
    • Manufacturing: Order → Approval (wait for manager) → Production
    • Publishing: Draft → Review (wait for editor) → Publish
    
    This is PRODUCTION-LEVEL capability! 🏢
    """)


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("18 - WORKFLOW REQUEST/RESPONSE (BONUS)")
    print("External integration and human-in-loop for workflows")
    print("="*70)
    
    example_1_request_executor()
    example_2_human_in_loop()
    example_3_api_integration()
    example_4_benefits()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ RequestInfoExecutor for external requests
    ✅ RequestInfoEvent when workflow needs input
    ✅ send_responses_streaming() to respond
    ✅ Workflows can pause and resume
    ✅ Integrate with APIs and humans
    ✅ Production-level interactive workflows
    
    📝 NEXT STEPS:
    ✓ Run: python 18_workflow_request_response.py
    ✓ Next: 19_complete_use_cases.py (real-world examples!)
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

