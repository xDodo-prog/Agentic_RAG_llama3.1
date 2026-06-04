from load_documents import load_documents
from split_documents import split_documents
from chroma_store import vectorstore


def index_documents():
    documents = load_documents("documents")

    if not documents:
        print("Aucun document à indexer.")
        return

    chunks = split_documents(documents)

    if not chunks:
        print("Aucun chunk à envoyer vers ChromaDB.")
        return

    vectorstore.add_documents(chunks)

    print(f"{len(chunks)} chunks envoyés vers ChromaDB.")


if __name__ == "__main__":
    index_documents()