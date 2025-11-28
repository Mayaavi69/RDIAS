from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from app.agents.supervisor import get_supervisor_chain
from app.agents.resume_agent import get_resume_agent_chain
from app.agents.job_agent import get_job_agent_chain
from app.agents.skill_gap_agent import get_skill_gap_agent_chain
from app.agents.interview_agent import get_interview_agent_chain
from app.core.llm import get_llm

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    session_id: str
    context: dict = {}

@router.post("/chat")
async def chat_endpoint(request: ChatRequest):
    """
    Unified chat endpoint.
    Uses Supervisor Agent to route to the correct sub-agent.
    """
    # 1. Supervisor decides route
    supervisor = get_supervisor_chain()
    route = supervisor.invoke({"input": request.message})
    target_agent = route.target_agent
    
    response = {}
    
    # 2. Invoke specific agent
    if target_agent == "resume_agent":
        agent = get_resume_agent_chain()
        # Expecting context to have resume_text
        if "resume_text" not in request.context:
            return {"error": "resume_text required in context for resume agent"}
        res = agent.invoke({
            "resume_text": request.context["resume_text"],
            "target_role": request.context.get("target_role", "")
        })
        response = res.dict()
        
    elif target_agent == "job_agent":
        agent = get_job_agent_chain()
        if "profile_text" not in request.context:
            return {"error": "profile_text required in context for job agent"}
        res = agent.invoke({"profile_text": request.context["profile_text"]})
        response = res.dict()
        
    elif target_agent == "interview_agent":
        # For interview, we just return a simple response for now
        # In a real app, we'd manage history via session_id
        llm = get_llm()
        res = llm.invoke(request.message)
        response = {"response": res.content}
        
    elif target_agent == "rag_agent":
        from app.agents.rag_agent import get_rag_agent_chain
        agent = get_rag_agent_chain()
        res = agent.invoke(request.message)
        response = {"response": res}
        
    else: # general_chat
        llm = get_llm()
        res = llm.invoke(request.message)
        response = {"response": res.content}
        
    return {
        "agent": target_agent,
        "result": response
    }
