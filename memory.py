"""
Memory management for the Personal AI Agent.
Handles conversation history and context.
"""

from langchain.memory import ConversationBufferMemory


def initialize_memory():
    """
    Initialize and return a new ConversationBufferMemory.
    Returns memory with human prefix "User" and AI prefix "Assistant".
    """
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        human_prefix="User",
        ai_prefix="Assistant",
        return_messages=True
    )
    return memory


def format_memory_to_string(memory):
    """
    Convert memory object to a readable string format.
    Useful for debugging or displaying conversation history.
    """
    if memory is None:
        return ""
    
    messages = memory.chat_memory.messages
    if not messages:
        return "No conversation history yet."
    
    formatted = []
    for msg in messages:
        role = "User" if msg.type == "human" else "Assistant"
        formatted.append(f"{role}: {msg.content}")
    
    return "\n".join(formatted)


def clear_memory(memory):
    """
    Clear all messages from the memory.
    Returns a fresh, empty memory object.
    """
    memory.clear()
    return memory
