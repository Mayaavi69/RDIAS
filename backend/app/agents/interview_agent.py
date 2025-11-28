from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from app.core.llm import get_llm

system_prompt = """
You are an expert Technical Interviewer.
Conduct a mock interview for the role of {role}.
Ask one question at a time. Wait for the candidate's response.
After 5 questions, provide a summary of feedback.
Be professional but encouraging.
"""

def get_interview_agent_chain():
    llm = get_llm(model_name="llama3", temperature=0.7)
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}"),
    ])
    chain = prompt | llm
    return chain
