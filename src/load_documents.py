from pathlib import Path
from typing import List

from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader


def load_documents(folder_path: str = "documents") -> List[Document]:
    documents = []
    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(
            f"Le dossier '{folder_path}' n'existe pas. "
            "Crée un dossier documents/ et ajoute tes PDF dedans."
        )

    pdf_files = list(folder.glob("*.pdf"))

    if not pdf_files:
        print(f"Aucun fichier PDF trouvé dans le dossier '{folder_path}'.")
        return []

    for pdf_file in pdf_files:
        print(f"Chargement du fichier : {pdf_file.name}")

        loader = PyPDFLoader(str(pdf_file))
        docs = loader.load()

        for doc in docs:
            doc.metadata["source"] = pdf_file.name

        documents.extend(docs)

    print(f"{len(documents)} pages chargées depuis {len(pdf_files)} PDF.")

    return documents