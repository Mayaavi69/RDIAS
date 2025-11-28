from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from app.core.llm import get_llm
from app.core.vector_store import get_vector_store

system_prompt = """
You are a helpful assistant for the placement cell.
Answer the user's question based ONLY on the following context.
If the answer is not in the context, say "I don't have that information."

Context:
{context}
"""

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def get_rag_agent_chain():
    llm = get_llm(model_name="llama3", temperature=0)
    vector_store = get_vector_store()
    retriever = vector_store.as_retriever()
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{question}"),
    ])
    
    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return rag_chain
