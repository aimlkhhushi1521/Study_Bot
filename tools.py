"""
Tool definitions for the Personal AI Agent.
Includes Wikipedia search, calculator, and other utility tools.
"""

from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.tools import Tool
import numexpr
import re


def create_wikipedia_tool():
    """Create and return a Wikipedia search tool."""
    wikipedia_api_wrapper = WikipediaAPIWrapper(
        top_k_results=3,
        doc_content_chars_max=1000,
        lang='en'
    )
    wikipedia_tool = WikipediaQueryRun(api_wrapper=wikipedia_api_wrapper)
    return wikipedia_tool


def calculator_function(expression: str) -> str:
    """
    Safely evaluate a mathematical expression using numexpr.
    Returns the result as a string.
    """
    try:
        # Clean the expression to only allow safe characters
        allowed_chars = r'[\d\s\+\-\*\/\.\(\)\^]'
        cleaned = re.sub(r'[^' + allowed_chars[1:-1] + r']', '', expression)
        
        # Replace ^ with ** for power operations
        cleaned = cleaned.replace('^', '**')
        
        # Evaluate the expression
        result = numexpr.evaluate(cleaned)
        return f"Result: {result}"
    except Exception as e:
        return f"Error calculating expression: {str(e)}"


def create_calculator_tool():
    """Create and return a calculator tool."""
    calculator_tool = Tool(
        name="Calculator",
        func=calculator_function,
        description="Useful for when you need to answer questions about math. Input should be a mathematical expression (e.g., '2 + 2', 'sqrt(144)', '10 * 5')."
    )
    return calculator_tool


def get_all_tools():
    """Return a list of all available tools."""
    # Only Wikipedia tool - calculator removed for better Groq compatibility
    tools = [
        create_wikipedia_tool()
    ]
    return tools
