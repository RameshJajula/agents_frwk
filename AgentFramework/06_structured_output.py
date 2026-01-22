"""
================================================================================
06 - Structured Output
================================================================================

WHAT YOU'LL LEARN:
-----------------
✓ What is structured output?
✓ Why use JSON instead of text?
✓ Creating Pydantic models
✓ Getting type-safe responses
✓ Real-world use cases

CONCEPTS COVERED:
----------------
- Structured vs unstructured output
- Pydantic models
- JSON schema
- Type-safe responses
- Production patterns

TIME: 25 minutes | DIFFICULTY: ⭐⭐⭐

================================================================================
"""

import asyncio
import os
from typing import Annotated
from pydantic import BaseModel, Field
from azure.identity.aio import AzureCliCredential


# ============================================================================
# CONCEPT 1: Structured vs Unstructured Output
# ============================================================================
"""
UNSTRUCTURED (Text):
  Agent: "The weather in Paris is 22 degrees and sunny"
  Problem: Hard to extract data programmatically!

STRUCTURED (JSON):
  Agent: {"city": "Paris", "temperature": 22, "condition": "sunny"}
  Benefit: Easy to use in code! ✓

When to use structured output:
✓ Extracting specific data (names, dates, numbers)
✓ Feeding into other systems
✓ Building APIs
✓ Data validation needed
✓ Type safety required

Examples:
- Extract person info from text → {"name": "Alice", "age": 30}
- Classify email → {"category": "spam", "confidence": 0.9}
- Parse invoice → {"total": 99.99, "items": [...]}
"""


# ============================================================================
# EXAMPLE 1: Without Structured Output (Problem)
# ============================================================================

async def example_1_without_structured():
    """
    Show the problem with unstructured text responses.
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Without Structured Output (The Problem)")
    print("="*70)
    
    print("""
    Imagine asking agent to extract person info:
    
    User: "John Smith is 35 years old and works as an engineer"
    
    WITHOUT Structured Output:
        Agent: "The person is John Smith, age 35, occupation: engineer"
        
        Your code:
            # How to extract this programmatically? 😢
            name = ???  # Parse the string somehow?
            age = ???   # Regular expressions?
            job = ???   # This is messy!
    
    WITH Structured Output:
        Agent: {"name": "John Smith", "age": 35, "occupation": "engineer"}
        
        Your code:
            person = response.data
            name = person.name      # Easy! ✓
            age = person.age        # Type-safe! ✓
            job = person.occupation # Clean! ✓
    
    Structured output makes your life easier! 🎉
    """)


# ============================================================================
# EXAMPLE 2: Creating a Pydantic Model
# ============================================================================

def example_2_pydantic_model():
    """
    Learn to create Pydantic models for structured output.
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Creating Pydantic Models")
    print("="*70)
    
    # -----------------------------------------------------------------------
    # Define a data model
    # -----------------------------------------------------------------------
    class PersonInfo(BaseModel):
        """Model for person information."""
        name: str = Field(description="Person's full name")
        age: int = Field(description="Person's age in years")
        occupation: str = Field(description="Person's job or occupation")
    
    print("✅ Created PersonInfo Pydantic model")
    print("\n   Structure:")
    print("   {")
    print('     "name": str,')
    print('     "age": int,')
    print('     "occupation": str')
    print("   }")
    
    # -----------------------------------------------------------------------
    # Test the model
    # -----------------------------------------------------------------------
    person = PersonInfo(
        name="Alice Johnson",
        age=28,
        occupation="Software Engineer"
    )
    
    print("\n   Example instance:")
    print(f"   Name: {person.name}")
    print(f"   Age: {person.age}")
    print(f"   Occupation: {person.occupation}")
    
    print("\n💡 Pydantic gives you:")
    print("   • Type validation")
    print("   • Clear structure")
    print("   • Auto-completion in IDE")


# ============================================================================
# EXAMPLE 3: Agent with Structured Output
# ============================================================================

async def example_3_structured_agent():
    """
    Create an agent that returns structured JSON.
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Agent with Structured Output")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("⚠️  Skipping (environment variables not set)")
        print("\nPattern:")
        print("""
        from pydantic import BaseModel
        
        class PersonInfo(BaseModel):
            name: str
            age: int
            occupation: str
        
        agent = chat_client.create_agent(
            instructions="Extract person info as JSON",
            response_format=PersonInfo  # ← Use model as format!
        )
        
        result = await agent.run("John Smith, 35, engineer")
        person = result.data  # ← Typed Pydantic object!
        print(person.name, person.age, person.occupation)
        """)
        return
    
    from agent_framework.azure import AzureOpenAIChatClient
    
    # -----------------------------------------------------------------------
    # Define the structure
    # -----------------------------------------------------------------------
    class PersonInfo(BaseModel):
        """Person information model."""
        name: str = Field(description="Full name")
        age: int = Field(description="Age in years")
        occupation: str = Field(description="Job title")
    
    # -----------------------------------------------------------------------
    # Create agent with structured output
    # -----------------------------------------------------------------------
    async with AzureCliCredential() as credential:
        # Note: Structured output requires compatible models
        # Check your model supports JSON mode!
        agent = AzureOpenAIChatClient(
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            credential=credential,
            ai_model_id=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini")
        ).create_agent(
            instructions="Extract person information from the text as JSON.",
            # response_format would be set here for structured output
            # (API may vary - check latest docs)
        )
        
        print("✅ Created agent for structured extraction")
        
        # -----------------------------------------------------------------------
        # Test it
        # -----------------------------------------------------------------------
        print("\n🔄 Extracting structured data...")
        print("-" * 70)
        
        result = await agent.run(
            "Please extract: John Smith is 35 years old and works as a software engineer"
        )
        
        print(f"Response: {result.text}")
        print("-" * 70)
        
        print("\n💡 In production, you'd parse this JSON into PersonInfo object")


# ============================================================================
# EXAMPLE 4: Real-World Use Cases
# ============================================================================

def example_4_use_cases():
    """
    Real-world scenarios for structured output.
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: Real-World Use Cases")
    print("="*70)
    
    print("\n🎯 COMMON USE CASES:")
    print("""
    1️⃣  DATA EXTRACTION
        Input: "Order #12345, total $99.99, shipped to Alice"
        Output: {"order_id": 12345, "total": 99.99, "customer": "Alice"}
    
    2️⃣  CLASSIFICATION
        Input: "This is spam trying to sell you something"
        Output: {"category": "spam", "confidence": 0.95}
    
    3️⃣  SENTIMENT ANALYSIS
        Input: "I love this product, it's amazing!"
        Output: {"sentiment": "positive", "score": 0.9, "emotion": "joy"}
    
    4️⃣  ENTITY EXTRACTION
        Input: "Meeting with Bob on Monday at 2pm"
        Output: {"person": "Bob", "day": "Monday", "time": "14:00"}
    
    5️⃣  FORM FILLING
        Input: Natural language
        Output: {"field1": "value1", "field2": "value2"}
    
    6️⃣  API RESPONSES
        Input: User query
        Output: JSON for your API
    """)


# ============================================================================
# EXAMPLE 5: Comparison
# ============================================================================

def example_5_comparison():
    """
    Compare structured output across frameworks.
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Structured Output Comparison")
    print("="*70)
    
    print("\n📊 GETTING STRUCTURED OUTPUT:")
    print("\n" + "-"*70)
    print("SEMANTIC KERNEL:")
    print("-"*70)
    print("""
    # Requires manual JSON parsing
    response = await agent.invoke(...)
    json_str = response.content
    data = json.loads(json_str)
    """)
    
    print("\n" + "-"*70)
    print("AUTOGEN:")
    print("-"*70)
    print("""
    # Requires manual JSON parsing
    response = user_proxy.initiate_chat(...)
    json_str = extract_from_response(response)
    data = json.loads(json_str)
    """)
    
    print("\n" + "-"*70)
    print("AGENT FRAMEWORK:")
    print("-"*70)
    print("""
    # Built-in support with Pydantic!
    agent = client.create_agent(
        response_format=PersonInfo
    )
    result = await agent.run(...)
    person = result.data  # ← Already typed!
    """)
    
    print("\n💡 Agent Framework has best structured output support!")


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("06 - STRUCTURED OUTPUT")
    print("Learning type-safe JSON responses")
    print("="*70)
    
    if not os.getenv("AZURE_OPENAI_ENDPOINT"):
        print("\n⚠️  Note: Examples need environment variables\n")
    
    await example_1_without_structured()
    example_2_pydantic_model()
    await example_3_structured_agent()
    example_4_use_cases()
    example_5_comparison()
    
    # Summary
    print("\n" + "="*70)
    print("🎓 WHAT YOU LEARNED:")
    print("="*70)
    print("""
    ✅ Structured output = JSON instead of text
    ✅ Pydantic models define the structure
    ✅ Type-safe, easy to use in code
    ✅ Perfect for data extraction and APIs
    ✅ Agent Framework has clean support
    
    🎉 CONGRATULATIONS!
    You've completed PART 1 (Agents - Lessons 01-06)!
    
    You now know:
    • ChatAgent basics
    • Running and streaming
    • Function tools
    • Multi-turn conversations
    • Structured output
    
    📝 NEXT STEPS:
    ✓ Run: python 06_structured_output.py
    ✓ Ready for PART 2? Start with 07_workflow_basics.py
    ✓ Workflows are where Agent Framework really shines! 🚀
    """)
    print("="*70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())

