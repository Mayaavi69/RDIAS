from langchain_core.prompts import ChatPromptTemplate
from langchain_core.pydantic_v1 import BaseModel, Field
from app.core.llm import get_llm

class ResumeAnalysis(BaseModel):
    """Structured analysis of a resume."""
    score: int = Field(..., description="Overall score out of 100.")
    strengths: list[str] = Field(..., description="List of strong points.")
    weaknesses: list[str] = Field(..., description="List of areas for improvement.")
    missing_keywords: list[str] = Field(..., description="Keywords missing for the target role.")
    suggestions: list[str] = Field(..., description="Actionable suggestions.")

system_prompt = """
You are an expert Resume Reviewer for MBA students.
Analyze the provided resume text against general best practices and the student's target role (if provided).
Be critical but constructive.
"""

def get_resume_agent_chain():
    llm = get_llm(model_name="llama3", temperature=0)
    structured_llm = llm.with_structured_output(ResumeAnalysis)
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "Resume Content:\n{resume_text}\n\nTarget Role (Optional): {target_role}"),
    ])
    return prompt | structured_llm
