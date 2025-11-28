from langchain_community.vectorstores import PGVector
from langchain_community.embeddings import HuggingFaceEmbeddings
from app.core.config import settings

def get_vector_store(collection_name: str = "documents"):
    """
    Returns a PGVector instance.
    """
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # Connection string for PGVector
    # Ensure the driver is asyncpg or psycopg2 depending on usage, 
    # but LangChain PGVector usually uses psycopg2.
    connection_string = str(settings.DATABASE_URL).replace("postgresql+asyncpg", "postgresql")
    
    return PGVector(
        collection_name=collection_name,
        connection_string=connection_string,
        embedding_function=embeddings,
    )
