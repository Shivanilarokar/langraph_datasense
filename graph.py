from state import reflector
import os 
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langgraph.graph import Graph , START , END
load_dotenv()
from  langchain_core.messages import HumanMessage  
from langchain.prompts import PromptTemplate 



# Create nodes 

# 1 ) Generation Node 
def generate_node(input: reflector) -> reflector:
    PRD = input["Product_Requirement_document"]
    Previous_generated_stories = input["Generated_user_stories"][-1]
    Feedback_from_generated_stories = input["Feedback_from_generated_user_stories"]

    prompt = """ 
You are a highly skilled Technical Product Manager with expertise in writing clear, concise, and high-quality user stories. 
Your task is to generate 5 user stories with well-defined acceptance criteria based on the inputs provided below.

If the previously generated user stories and feedback are missing, directly create new user stories using only the product requirement document.

Inputs:
- Product Requirement Document: {PRD}
- Previous generated user stories [optional]:{Previous_generated_stories}
- Feedback from Generated User Stories [optional]: {Feedback_from_generated_stories}

Output Format:
Provide exactly 5 user stories, each including:
1. **User Story:** Written in standard agile format (e.g., "As a [user], I want to [goal] so that [benefit].")
2. **Acceptance Criteria:** Clearly listed, testable, and outcome-oriented points.

Ensure the user stories are specific, actionable, and aligned with the given requirements and feedback.
""" 



prompt =PromptTemplate(input_variables=["PRD","Previous_generated_stories","Feedback_from_generated_stories"], template=prompt) 
