from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma


CHROMA_PATH = "chroma_db"

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

vectorstore = Chroma(
    persist_directory=CHROMA_PATH,
    embedding_function=embeddings
)