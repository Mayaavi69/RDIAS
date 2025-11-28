from langchain_core.prompts import ChatPromptTemplate
from langchain_core.pydantic_v1 import BaseModel, Field
from app.core.llm import get_llm

class SkillGapAnalysis(BaseModel):
    """Analysis of skill gaps."""
    missing_critical_skills: list[str] = Field(..., description="Must-have skills missing.")
    recommended_courses: list[str] = Field(..., description="Courses to bridge the gap.")
    estimated_time_to_bridge: str = Field(..., description="Time estimate (e.g., '2 weeks').")

system_prompt = """
You are a Skill Gap Analyst.
Compare the candidate's current skills against the target job description.
Identify critical gaps and suggest learning resources.
"""

def get_skill_gap_agent_chain():
    llm = get_llm(model_name="llama3", temperature=0)
    structured_llm = llm.with_structured_output(SkillGapAnalysis)
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "Current Skills: {current_skills}\nTarget Job Description: {job_description}"),
    ])
    return prompt | structured_llm
