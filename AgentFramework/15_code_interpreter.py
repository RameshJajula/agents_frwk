"""
================================================================================
15 - Code Interpreter (BONUS Advanced Topic)
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ What is HostedCodeInterpreterTool?
✓ Agents that write and execute code
✓ Python code execution in sandbox
✓ Data analysis and visualization
✓ Real-world code interpreter use cases

CONCEPTS COVERED:
----------------
- HostedCodeInterpreterTool
- Code execution in sandboxed environment
- Data analysis capabilities
- Chart/graph generation
- File handling with code

TIME: 40 minutes | DIFFICULTY: ⭐⭐⭐⭐

💻 AGENTS THAT CODE! 💻

================================================================================
"""

import asyncio
import os
from azure.identity.aio import AzureCliCredential


# ============================================================================
# CONCEPT 1: What is Code Interpreter?
# ============================================================================
"""
CODE INTERPRETER = Tool that lets agents write and execute Python code!

WITHOUT Code Interpreter:
    User: "Calculate factorial of 100"
    Agent: "That's approximately 9.33 × 10^157" ← Might be wrong!

WITH Code Interpreter:
    User: "Calculate factorial of 100"
    Agent: Writes Python code: math.factorial(100)
    Agent: Executes code in sandbox
    Agent: "The exact answer is 933262154439..." ← Accurate!

CAPABILITIES:
✓ Write Python code
✓ Execute code safely (sandboxed)
✓ Math calculations
✓ Data analysis
✓ Generate charts/graphs
✓ File manipulation
✓ Complex computations

This is POWERFUL! Like having a programmer agent! 💪
"""


# ============================================================================
# EXAMPLE 1: Basic Code Interpreter
# ============================================================================

async def example_1_basic_code_interpreter():
    """
    Create an agent with code execution capability.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Basic Code Interpreter")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("⚠️  Skipping (environment variables not set)")
        print("\nPattern:")
        print("""
        from agent_framework import ChatAgent, HostedCodeInterpreterTool
        from agent_framework.azure import AzureOpenAIResponsesClient
        from azure.identity import AzureCliCredential
        
        async with ChatAgent(
            chat_client=AzureOpenAIResponsesClient(
                credential=AzureCliCredential()
            ),
            instructions="You can write and execute Python code to solve problems.",
            tools=HostedCodeInterpreterTool()  # ← Code execution!
        ) as agent:
            result = await agent.run("Calculate the factorial of 20")
            print(result.text)
        
        Output: "The factorial of 20 is 2432902008176640000"
        
        The agent:
        1. Understood it needs calculation
        2. Wrote Python code: math.factorial(20)
        3. Executed it
        4. Returned exact result
        """)
        return
    
    from agent_framework import ChatAgent, HostedCodeInterpreterTool
    from agent_framework.azure import AzureOpenAIResponsesClient
    
    print("✅ Creating agent with code execution capability...")
    
    async with AzureCliCredential() as credential:
        async with ChatAgent(
            chat_client=AzureOpenAIResponsesClient(
                endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
                credential=credential,
                ai_model_id=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini")
            ),
            instructions=(
                "You are a helpful assistant that can write and execute Python code. "
                "Use code to solve mathematical and data analysis problems accurately."
            ),
            tools=HostedCodeInterpreterTool()
        ) as agent:
            
            print("\n🔄 Testing code execution...")
            print("-" * 70)
            
            result = await agent.run("Calculate the 15th Fibonacci number using Python code.")
            print(f"Agent: {result.text}")
            
            print("-" * 70)
            print("✅ Agent wrote and executed code!")


# ============================================================================
# EXAMPLE 2: Real-World Use Cases
# ============================================================================

def example_2_use_cases():
    """
    Real-world scenarios for code interpreter.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Code Interpreter Use Cases")
    print("="*70)
    
    print("""
    🎯 WHAT CAN CODE INTERPRETER DO?
    
    1️⃣  COMPLEX MATH
        User: "What's the 100th prime number?"
        Agent: Writes code to find it
        Result: 541 (accurate!)
    
    2️⃣  DATA ANALYSIS
        User: "Analyze this sales data: [...]"
        Agent: Writes pandas code
        Result: Mean, median, trends, insights
    
    3️⃣  VISUALIZATIONS
        User: "Create a bar chart of sales by month"
        Agent: Writes matplotlib code
        Result: Generated chart image!
    
    4️⃣  FILE PROCESSING
        User: "Parse this CSV and summarize"
        Agent: Reads CSV with Python
        Result: Structured summary
    
    5️⃣  SIMULATIONS
        User: "Simulate 1000 coin flips"
        Agent: Writes simulation code
        Result: Probability distribution
    
    6️⃣  STRING MANIPULATION
        User: "Extract all email addresses from this text"
        Agent: Uses regex in Python
        Result: List of emails
    
    7️⃣  DATE CALCULATIONS
        User: "How many days until Dec 31, 2025?"
        Agent: Calculates with datetime
        Result: Exact number of days
    
    8️⃣  SCIENTIFIC COMPUTING
        User: "Calculate standard deviation of [1,2,3,4,5]"
        Agent: Uses numpy
        Result: Precise calculation
    
    This is like having a DATA SCIENTIST agent! 📊
    """)


# ============================================================================
# EXAMPLE 3: Code Interpreter Safety
# ============================================================================

def example_3_safety():
    """
    Understanding code execution safety.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Code Interpreter Safety")
    print("="*70)
    
    print("""
    🛡️ SAFETY CONSIDERATIONS:
    
    SANDBOXED EXECUTION:
    ✓ Code runs in isolated environment
    ✓ No access to your file system
    ✓ No network access (usually)
    ✓ Limited resources
    ✓ Timeout protection
    
    WHAT'S SAFE:
    ✓ Math calculations
    ✓ Data analysis
    ✓ Chart generation
    ✓ String processing
    ✓ Standard Python libraries
    
    WHAT'S RESTRICTED:
    ✗ File system access (protected)
    ✗ Network calls (blocked)
    ✗ System commands (blocked)
    ✗ Infinite loops (timeout)
    
    BEST PRACTICES:
    1. Review code in production
    2. Set timeouts
    3. Limit execution time
    4. Monitor usage
    5. Log all executions
    6. Test thoroughly
    
    The sandbox keeps your system safe! 🔒
    """)


# ============================================================================
# EXAMPLE 4: Comparison
# ============================================================================

def example_4_comparison():
    """
    Compare code execution across frameworks.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Code Execution Comparison")
    print("="*70)
    
    print("""
    📊 CODE EXECUTION FEATURES:
    
    SEMANTIC KERNEL:
    • No built-in code interpreter
    • Need custom implementation
    • More complex
    
    AUTOGEN:
    • code_execution_config parameter
    • ConversableAgent can execute code
    • Docker or local execution
    • More setup required
    
    AGENT FRAMEWORK:
    • HostedCodeInterpreterTool() ← Built-in!
    • One line to enable
    • Managed sandbox
    • Simplest approach
    
    CODE COMPARISON:
    
    AutoGen:
        agent = ConversableAgent(
            ...,
            code_execution_config={"use_docker": False}
        )
    
    Agent Framework:
        agent = chat_client.create_agent(
            ...,
            tools=HostedCodeInterpreterTool()  # ← That's it!
        )
    
    Agent Framework wins for simplicity! 🏆
    """)


# ============================================================================
# EXAMPLE 5: Advanced Code Interpreter
# ============================================================================

def example_5_advanced():
    """
    Advanced code interpreter patterns.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Advanced Patterns")
    print("="*70)
    
    print("""
    💡 ADVANCED PATTERNS:
    
    1️⃣  DATA ANALYSIS AGENT
        agent = chat_client.create_agent(
            instructions=(
                "You are a data analyst. "
                "Use Python, pandas, numpy for analysis. "
                "Provide insights and visualizations."
            ),
            tools=HostedCodeInterpreterTool()
        )
        
        Use: Analyze uploaded datasets
    
    2️⃣  MATH TUTOR AGENT
        agent = chat_client.create_agent(
            instructions=(
                "You are a math tutor. "
                "Show your work by writing Python code. "
                "Explain each step."
            ),
            tools=HostedCodeInterpreterTool()
        )
        
        Use: Educational math assistance
    
    3️⃣  CHART GENERATOR AGENT
        agent = chat_client.create_agent(
            instructions=(
                "You create data visualizations. "
                "Use matplotlib or seaborn. "
                "Generate clear, professional charts."
            ),
            tools=HostedCodeInterpreterTool()
        )
        
        Use: Business intelligence, reporting
    
    4️⃣  COMBINED: Code + Other Tools
        agent = chat_client.create_agent(
            instructions="You are helpful.",
            tools=[
                HostedCodeInterpreterTool(),  # Code execution
                get_weather,                   # Weather function
                search_database                # Database function
            ]
        )
        
        Agent can use ANY tool as needed!
    """)


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("15 - CODE INTERPRETER (BONUS)")
    print("Agents that write and execute code!")
    print("="*70)
    
    await example_1_basic_code_interpreter()
    example_2_use_cases()
    example_3_safety()
    example_4_comparison()
    example_5_advanced()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ HostedCodeInterpreterTool() enables code execution
    ✅ Agents write and run Python code
    ✅ Perfect for math, data analysis, charts
    ✅ Sandbox keeps execution safe
    ✅ Simplest code execution of all frameworks
    ✅ Combine with other tools
    
    📝 NEXT STEPS:
    ✓ Run: python 15_code_interpreter.py
    ✓ Next: 16_telemetry_observability.py (monitoring!)
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

