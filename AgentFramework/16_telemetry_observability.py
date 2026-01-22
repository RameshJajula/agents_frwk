"""
================================================================================
16 - Telemetry & Observability (BONUS Advanced Topic)
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ What is OpenTelemetry?
✓ Monitoring agents and workflows
✓ setup_observability() function
✓ Exporting to Azure Monitor
✓ Production monitoring patterns

CONCEPTS COVERED:
----------------
- OpenTelemetry integration
- Tracing and metrics
- setup_observability()
- Azure Application Insights
- Production monitoring

TIME: 35 minutes | DIFFICULTY: ⭐⭐⭐⭐

📊 MONITOR EVERYTHING! 📊

================================================================================
"""

import asyncio


# ============================================================================
# CONCEPT 1: What is Observability?
# ============================================================================
"""
OBSERVABILITY = Understanding what your agents are doing!

In production, you NEED to know:
• What requests are coming in?
• How long does each agent take?
• Which tools are being called?
• Are there errors?
• What's the cost?
• Success/failure rates?

WITHOUT Observability:
    ❌ "Why is the agent slow?"  → Don't know!
    ❌ "Did the tool fail?"       → Can't tell!
    ❌ "What's our success rate?" → No data!

WITH Observability:
    ✅ See every agent call
    ✅ Track performance
    ✅ Debug issues
    ✅ Monitor costs
    ✅ Improve quality

OpenTelemetry = Industry standard for observability!
"""


# ============================================================================
# EXAMPLE 1: Enabling Observability
# ============================================================================

def example_1_enable_observability():
    """
    How to enable observability in Agent Framework.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Enabling Observability")
    print("="*70)
    
    print("""
    Agent Framework has BUILT-IN OpenTelemetry support!
    
    METHOD 1: Environment Variables (Simplest)
    
        # Set environment variables
        set ENABLE_OTEL=true
        set ENABLE_SENSITIVE_DATA=true  # Include prompts/responses
        
        # That's it! Telemetry auto-enabled
    
    METHOD 2: Programmatic (More Control)
    
        from agent_framework.observability import setup_observability
        
        # Enable with console output (for debugging)
        setup_observability(
            enable_sensitive_data=True  # See actual prompts/responses
        )
        
        # Your agent code here...
        # All calls are now traced!
    
    METHOD 3: Azure Application Insights (Production)
    
        setup_observability(
            applicationinsights_connection_string=(
                "InstrumentationKey=your-key-here"
            ),
            enable_sensitive_data=False  # Don't log sensitive data in prod
        )
        
        # Data goes to Azure Monitor!
    
    METHOD 4: Custom OTLP Endpoint
    
        setup_observability(
            otlp_endpoint="http://localhost:4317",  # Your collector
            enable_sensitive_data=True
        )
    
    
    ONE FUNCTION CALL = Complete observability! 🎉
    """)


# ============================================================================
# EXAMPLE 2: What Gets Traced?
# ============================================================================

def example_2_what_gets_traced():
    """
    Understand what data is collected.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: What Gets Traced?")
    print("="*70)
    
    print("""
    📊 TELEMETRY DATA COLLECTED:
    
    FOR AGENTS:
    ✓ Agent invocations (start/end)
    ✓ Input messages
    ✓ Output responses
    ✓ Tool calls
    ✓ Tool results
    ✓ Duration/latency
    ✓ Token usage
    ✓ Errors and exceptions
    
    FOR WORKFLOWS:
    ✓ Workflow execution (start/end)
    ✓ Executor invocations
    ✓ Message flow between executors
    ✓ Edge traversals
    ✓ State changes
    ✓ Checkpoints
    ✓ Custom events
    
    FOR FUNCTION TOOLS:
    ✓ Function calls
    ✓ Parameters
    ✓ Return values
    ✓ Execution time
    ✓ Errors
    
    
    EXAMPLE TRACE:
    
    agent.run("What's 2+2?")
    ├─ Span: agent.invoke (duration: 1.2s)
    │  ├─ Input: "What's 2+2?"
    │  ├─ Span: llm.chat.completion (0.8s)
    │  │  ├─ Model: gpt-4o-mini
    │  │  ├─ Tokens: 15 input, 8 output
    │  │  └─ Response: "4"
    │  └─ Output: "The answer is 4"
    
    VISIBILITY INTO EVERYTHING! 👀
    """)


# ============================================================================
# EXAMPLE 3: Production Monitoring
# ============================================================================

def example_3_production_monitoring():
    """
    Production monitoring patterns.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Production Monitoring")
    print("="*70)
    
    print("""
    🏢 PRODUCTION SETUP:
    
    from agent_framework.observability import setup_observability
    import logging
    
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    
    # Setup observability
    setup_observability(
        applicationinsights_connection_string=os.getenv(
            "APPLICATIONINSIGHTS_CONNECTION_STRING"
        ),
        enable_sensitive_data=False,  # ← Important for production!
    )
    
    # Create agents...
    # All activity now flows to Azure Monitor!
    
    
    AZURE MONITOR DASHBOARD SHOWS:
    📊 Request rate
    📊 Average response time
    📊 Error rate
    📊 Success rate
    📊 Token usage
    📊 Cost tracking
    📊 Performance trends
    
    
    ALERTS YOU CAN SET:
    🚨 Error rate > 5%
    🚨 Response time > 3 seconds
    🚨 Daily cost > $100
    🚨 Success rate < 95%
    
    
    ENABLE SENSITIVE_DATA ONLY IN DEV!
    ⚠️  In production: enable_sensitive_data=False
    ⚠️  Reason: Don't log user data/PII
    ⚠️  Compliance and privacy!
    """)


# ============================================================================
# EXAMPLE 4: Custom Metrics
# ============================================================================

def example_4_custom_metrics():
    """
    Adding custom metrics and spans.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Custom Metrics")
    print("="*70)
    
    print("""
    You can add CUSTOM telemetry!
    
    from agent_framework.observability import get_tracer, get_meter
    
    # Get tracer for custom spans
    tracer = get_tracer()
    
    # Get meter for custom metrics
    meter = get_meter()
    
    # Create custom counter
    request_counter = meter.create_counter(
        "custom_agent_requests",
        description="Number of agent requests by type"
    )
    
    # Use in your code
    with tracer.start_as_current_span("custom_operation"):
        # Your custom logic
        process_something()
        
        # Increment counter
        request_counter.add(1, {"request_type": "analysis"})
    
    
    CUSTOM SPAN EXAMPLE:
    
    with tracer.start_as_current_span("data_processing"):
        # Load data
        data = load_data()
        
        # Process
        with tracer.start_as_current_span("analysis"):
            result = analyze(data)
        
        # Save
        with tracer.start_as_current_span("save"):
            save_result(result)
    
    Shows in trace:
    ├─ data_processing (3.5s)
       ├─ analysis (2.0s)
       └─ save (1.5s)
    
    Perfect for debugging performance! 🔍
    """)


# ============================================================================
# EXAMPLE 5: Comparison
# ============================================================================

def example_5_comparison():
    """
    Compare observability across frameworks.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Observability Comparison")
    print("="*70)
    
    print("""
    📊 OBSERVABILITY SUPPORT:
    
    SEMANTIC KERNEL:
    • Built-in OpenTelemetry
    • Good support
    • Manual setup required
    
    AUTOGEN:
    • MLflow integration (Databricks)
    • Custom logging needed otherwise
    • More setup
    
    AGENT FRAMEWORK:
    • Built-in OpenTelemetry ✓
    • One function: setup_observability()
    • Automatic tracing
    • Simplest setup! 🏆
    
    CODE COMPARISON:
    
    Agent Framework (Simplest):
        from agent_framework.observability import setup_observability
        setup_observability()  # Done!
    
    Others:
        # More configuration code needed...
    
    Agent Framework wins for ease of use!
    """)


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("16 - TELEMETRY & OBSERVABILITY (BONUS)")
    print("Monitoring and debugging")
    print("="*70)
    
    example_1_enable_observability()
    example_2_what_gets_traced()
    example_3_production_monitoring()
    example_4_custom_metrics()
    example_5_comparison()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ setup_observability() enables monitoring
    ✅ OpenTelemetry industry standard
    ✅ Traces agent calls, tool usage, workflows
    ✅ Export to Azure Monitor, OTLP, console
    ✅ Custom metrics and spans
    ✅ Production monitoring patterns
    
    📝 NEXT STEPS:
    ✓ Run: python 16_telemetry_observability.py
    ✓ Next: 17_memory_context.py (advanced memory!)
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

