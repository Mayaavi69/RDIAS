from langchain_core.prompts import ChatPromptTemplate
from langchain_core.pydantic_v1 import BaseModel, Field
from app.core.llm import get_llm

class JobMatch(BaseModel):
    """Structured job matching result."""
    matches: list[str] = Field(..., description="List of job titles that match the profile.")
    reasoning: str = Field(..., description="Why these jobs were selected.")
    missing_skills: list[str] = Field(..., description="Skills the candidate lacks for these roles.")

system_prompt = """
You are a Job Matching Specialist.
Based on the candidate's profile and skills, recommend suitable job roles.
Consider their experience level and specialization.
"""

def get_job_agent_chain():
    llm = get_llm(model_name="llama3", temperature=0)
    structured_llm = llm.with_structured_output(JobMatch)
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "Candidate Profile:\n{profile_text}"),
    ])
    return prompt | structured_llm
