from typing import TypedDict , Annotated 
# TypedDict → for defining dictionary schemas
# Annotated → for attaching extra metadata to type hints

from langgraph.graph.message import add_messages 

# langgraph.graph.message - Handles chat messages between graph nodes
# add_messages - reducer Function to safely merge message lists (chat history)

class reflector(TypedDict):
    Product_Requirement_document = str
    Generated_user_stories = Annotated[list[AnyMessage], add_messages]
    Feedback_from_generated_user_stories = str




