"""
================================================================================
13 - Human Approvals (BONUS Advanced Topic)
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ Human-in-the-Loop for function approvals
✓ @ai_function decorator with approval_mode
✓ Approval request handling
✓ Use cases for human oversight
✓ Production approval patterns

CONCEPTS COVERED:
----------------
- approval_mode parameter
- FunctionApprovalRequest
- create_response() method
- Approval workflows
- Safety and governance

TIME: 30 minutes | DIFFICULTY: ⭐⭐⭐⭐

🛡️ CRITICAL FOR HIGH-STAKES OPERATIONS! 🛡️

================================================================================
"""

import asyncio
import os
from typing import Annotated
from pydantic import Field
from azure.identity.aio import AzureCliCredential


# ============================================================================
# CONCEPT 1: Why Human Approvals?
# ============================================================================
"""
HUMAN APPROVALS = Require human permission before executing tools

WHY?

❌ Without Approval:
    User: "Delete all customer records from last year"
    Agent: Calls delete_records() → DATA LOST! 😱

✅ With Approval:
    User: "Delete all customer records from last year"
    Agent: "I need approval to delete_records(year=2024)"
    Human: Reviews → Approves/Rejects
    Agent: Executes only if approved ✓

HIGH-STAKES USE CASES:
• Financial transactions
• Data deletion
• Sending emails
• Making purchases
• Modifying databases
• Legal documents
• Medical decisions

This is CRITICAL for production safety! 🛡️
"""


# ============================================================================
# EXAMPLE 1: Function with Approval Required
# ============================================================================

def example_1_approval_function():
    """
    Define a function that requires approval.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Function Requiring Approval")
    print("="*70)
    
    print("""
    Use @ai_function decorator with approval_mode!
    
    from agent_framework import ai_function
    from typing import Annotated
    from pydantic import Field
    
    # Normal function (no approval)
    @ai_function
    def get_weather(
        city: Annotated[str, Field(description="City name")]
    ) -> str:
        '''Get weather - safe operation.'''
        return f"Weather in {city}: 22°C"
    
    # Function requiring approval
    @ai_function(approval_mode="always_require")  # ← Requires approval!
    def delete_customer(
        customer_id: Annotated[int, Field(description="Customer ID")]
    ) -> str:
        '''Delete customer - dangerous operation!'''
        # This won't execute without human approval
        return f"Deleted customer {customer_id}"
    
    
    KEY DIFFERENCE:
    • get_weather() - Executes automatically (safe)
    • delete_customer() - Requires approval (dangerous)
    
    
    APPROVAL MODES:
    • None (default) - No approval needed, executes automatically
    • "always_require" - ALWAYS requires human approval
    
    
    USE APPROVAL FOR:
    ✓ Destructive operations (delete, modify)
    ✓ Financial transactions
    ✓ Sending communications
    ✓ Accessing sensitive data
    ✓ Any high-stakes action
    """)


# ============================================================================
# EXAMPLE 2: Agent with Approval-Required Tools
# ============================================================================

async def example_2_agent_with_approvals():
    """
    Create agent with both approved and non-approved tools.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Agent with Mixed Tools")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("⚠️  Skipping (environment variables not set)")
        print("\nPattern:")
        print("""
        from agent_framework import ai_function, ChatAgent
        
        # Safe tool (no approval)
        @ai_function
        def read_data(id: int) -> str:
            return f"Data for {id}"
        
        # Dangerous tool (requires approval)
        @ai_function(approval_mode="always_require")
        def delete_data(id: int) -> str:
            return f"Deleted {id}"
        
        # Create agent with both tools
        agent = chat_client.create_agent(
            instructions="You are helpful but cautious.",
            tools=[read_data, delete_data]
        )
        
        # Run agent
        result = await agent.run("Delete data 123")
        
        # Check for approval requests
        if result.user_input_requests:
            for request in result.user_input_requests:
                print(f"Approval needed for: {request.function_call.name}")
                print(f"Arguments: {request.function_call.arguments}")
                
                # Show to human
                approved = get_human_approval()  # Your code
                
                # Send response
                response_msg = ChatMessage(
                    role="user",
                    contents=[request.create_response(approved)]
                )
                
                result = await agent.run(response_msg, thread=thread)
        """)
        return
    
    # This example shows the pattern, actual implementation may vary
    print("✅ Agent can have:")
    print("   • Some tools that execute automatically")
    print("   • Some tools that require approval")
    print("\n💡 This gives you fine-grained control!")


# ============================================================================
# EXAMPLE 3: Handling Approval Requests
# ============================================================================

def example_3_approval_flow():
    """
    Understanding the complete approval flow.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Complete Approval Flow")
    print("="*70)
    
    print("""
    🔄 APPROVAL WORKFLOW:
    
    1. User sends request
       ↓
    2. Agent wants to use approved-required function
       ↓
    3. Agent returns approval request (not result!)
       ↓
    4. Your code checks: result.user_input_requests
       ↓
    5. Show details to human:
       • Function name
       • Arguments
       • What it will do
       ↓
    6. Human decides: Approve or Reject
       ↓
    7. Create response: request.create_response(True/False)
       ↓
    8. Send back to agent
       ↓
    9. Agent executes if approved, or explains if rejected
    
    
    CODE FLOW:
    
    # Step 1: Run agent
    result = await agent.run("Delete customer 123", thread=thread)
    
    # Step 2: Check for approval requests
    if result.user_input_requests:
        for req in result.user_input_requests:
            # Step 3: Show to human
            print(f"Approve {req.function_call.name}?")
            print(f"Args: {req.function_call.arguments}")
            
            # Step 4: Get approval
            approved = input("Approve? (y/n): ") == "y"
            
            # Step 5: Create response
            response = req.create_response(approved)
            
            # Step 6: Send back
            from agent_framework import ChatMessage, Role
            msg = ChatMessage(role=Role.USER, contents=[response])
            result = await agent.run(msg, thread=thread)
    
    # Step 7: Get final result
    print(result.text)
    """)


# ============================================================================
# EXAMPLE 4: Real-World Use Cases
# ============================================================================

def example_4_use_cases():
    """
    Real-world scenarios requiring approvals.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Real-World Approval Use Cases")
    print("="*70)
    
    print("""
    🎯 SCENARIOS REQUIRING APPROVAL:
    
    1️⃣  FINANCIAL OPERATIONS
        @ai_function(approval_mode="always_require")
        def make_payment(amount: float, recipient: str):
            # Transfer money
        
        Why? Prevent unauthorized transactions!
    
    2️⃣  DATA DELETION
        @ai_function(approval_mode="always_require")
        def delete_records(table: str, where: str):
            # Delete from database
        
        Why? Prevent accidental data loss!
    
    3️⃣  EMAIL SENDING
        @ai_function(approval_mode="always_require")
        def send_email(to: str, subject: str, body: str):
            # Send email
        
        Why? Review before sending!
    
    4️⃣  CLOUD RESOURCE CHANGES
        @ai_function(approval_mode="always_require")
        def scale_servers(count: int):
            # Change infrastructure
        
        Why? Prevent cost overruns!
    
    5️⃣  LEGAL/COMPLIANCE ACTIONS
        @ai_function(approval_mode="always_require")
        def generate_contract(terms: dict):
            # Create legal document
        
        Why? Legal review required!
    
    
    GENERAL RULE:
    ✓ Read operations → No approval needed
    ✓ Write operations → Consider approval
    ✓ Destructive operations → ALWAYS require approval
    ✓ Financial operations → ALWAYS require approval
    """)


# ============================================================================
# EXAMPLE 5: Best Practices
# ============================================================================

def example_5_best_practices():
    """
    Best practices for approval workflows.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Best Practices")
    print("="*70)
    
    print("""
    💡 BEST PRACTICES:
    
    1️⃣  CLEAR FUNCTION DESCRIPTIONS
        @ai_function(
            approval_mode="always_require",
            description="⚠️ DELETES customer data permanently"
        )
        def delete_customer(...):
            ...
        
        Why? Humans need clear warning!
    
    2️⃣  SHOW FULL CONTEXT
        When requesting approval:
        • Function name
        • All arguments and values
        • What will happen
        • Potential impact
        
        "Approve delete_customer(id=123, reason='inactive')?"
    
    3️⃣  AUDIT LOGGING
        Log every approval:
        • Who approved
        • When
        • What function
        • What arguments
        • Approved or rejected
        
        For compliance and debugging!
    
    4️⃣  TIMEOUT HANDLING
        What if human doesn't respond?
        • Set timeout
        • Default to reject
        • Notify admin
    
    5️⃣  APPROVAL LEVELS
        Different operations, different approvers:
        • Junior approval: < $100
        • Senior approval: $100-$1000
        • Executive approval: > $1000
    
    6️⃣  REJECTION HANDLING
        If human rejects:
        • Explain why to user
        • Suggest alternatives
        • Log the rejection
    """)


# ============================================================================
# EXAMPLE 6: Comparison
# ============================================================================

def example_6_comparison():
    """
    Compare approval patterns across frameworks.
    """
    print("\n" + "="*70)
    print("EXAMPLE 6: Human Approval Comparison")
    print("="*70)
    
    print("""
    📊 HUMAN APPROVAL PATTERNS:
    
    SEMANTIC KERNEL:
    • No built-in approval for functions
    • Need custom implementation
    • More code required
    
    AUTOGEN:
    • human_input_mode="ALWAYS" or "TERMINATE"
    • Asks for ALL actions or at end
    • Less granular control
    
    AGENT FRAMEWORK:
    • @ai_function(approval_mode="always_require")
    • Per-function granular control! ✓
    • Built-in, clean API
    • Most flexible
    
    Winner: Agent Framework for fine-grained control! 🏆
    """)


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("13 - HUMAN APPROVALS (BONUS)")
    print("Function-level approval for safety")
    print("="*70)
    
    example_1_approval_function()
    await example_2_agent_with_approvals()
    example_3_approval_flow()
    example_4_use_cases()
    example_5_best_practices()
    example_6_comparison()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ approval_mode="always_require" for dangerous functions
    ✅ result.user_input_requests to check for approvals
    ✅ request.create_response(True/False) to approve/reject
    ✅ Fine-grained control per function
    ✅ Critical for production safety
    ✅ Audit logging for compliance
    
    📝 NEXT STEPS:
    ✓ Run: python 13_human_approvals.py
    ✓ Next: 14_agent_as_tool.py (nested agents!)
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

