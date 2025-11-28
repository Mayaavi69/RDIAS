from typing import Literal
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.pydantic_v1 import BaseModel, Field
from app.core.llm import get_llm

# Define the available agents
class RouteQuery(BaseModel):
    """Route a user query to the most relevant agent."""
    target_agent: Literal["resume_agent", "job_agent", "interview_agent", "rag_agent", "general_chat"] = Field(
        ...,
        description="The agent that should handle the user query."
    )

system_prompt = """
You are the Supervisor AI for 'Upadhyai', a student placement preparation platform.
Your job is to route the user's message to the correct specialized agent.

Agents:
1. resume_agent: Handles resume parsing, scoring, and improvement suggestions. Keywords: resume, CV, review my resume.
2. job_agent: Handles job search, matching, and recommendations. Keywords: find jobs, job matching, vacancies.
3. interview_agent: Handles mock interviews and interview preparation. Keywords: mock interview, interview prep, practice.
4. rag_agent: Handles questions about institutional policies, rules, FAQs, or placement guidelines. Keywords: policy, rules, eligibility, placement cell.
5. general_chat: Handles general queries, greetings, or questions about the platform itself.

If you are unsure, default to 'general_chat'.
"""

def get_supervisor_chain():
    llm = get_llm(model_name="llama3", temperature=0)
    structured_llm = llm.with_structured_output(RouteQuery)
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
    ])
    return prompt | structured_llm
