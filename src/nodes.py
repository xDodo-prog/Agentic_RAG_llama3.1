from langchain_ollama import ChatOllama
from chroma_store import vectorstore

# Dans le fichier ici nous allons creer tout les nodes 

llm = ChatOllama(
    model="llama3.1",
    temperature=0
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 4}
)

# route_question_node permet a IA de choisir si on a besoin de chercher dans 
# les documents locaux RAG ou sur internet pour linformation


def route_question_node(state):
    print("Routing question ...")
    question = state["question"]
    
    prompt = f"""
You are a router for an Agentic RAG system.

Decide wheter the question should be answered using:
- local_documents
- web_search

Use local_documents if the question seems related to the indexed PDF documents.
Use web_search if the question asks about recent, 
external, or unknown information.abs

Question:
{question}

Return only one word:
local_documents
or
web_search
"""

    response = llm.invoke(prompt)
    route = response.content.strip().lower()
    
    if "web" in route:
        route = "web_search"
    else:
        route = "local_documents"
    
    return {"route": route}

# retrieve_node permet de recuperer les contents des docs a laire de la 
# fonction retriever et de parse la reponse pour le llm


def retrieve_node(state):
    print("Retrieving documents ...")
    question = state["question"]
    
    docs = retriever.invoke(question)
    
    context = "\n\n".join(
        f"Source: {doc.metadata.get('source', 'Unknown')}\n"
        f"Page: {doc.metadata.get('page', 'Unknown')}\n"
        f"content: {doc.page_content}"
        for doc in docs
    )
    
    return {
        "documents": docs,
        "context": context,
        "attempts": state.get("attempts", 0) + 1
    }
    
# Grade node permet de determiner si les documents recuperes sont pertinents


def grade_documents_node(state):
    print("Grading documents ...")
    question = state["question"]
    context = state["context"]
    
    prompt = f"""
You are a document grader.

Your task is to decide whether the retrieved context is relevant.

Question:
{question}

Retrieved context:
{context}

Return only:
relevant 
or 
not_relevant
"""

    response = llm.invoke(prompt)
    grade = response.content.strip().lower()
    
    if "not" in grade:
        return {"decision": "web_search"}
    
    return {"decision": "generate"}


# Au lieu de faire un web search on fere un placeholder, 
# normallement on utilisera tavily for le web search


def web_search_node(state):
    question = state["question"]
    
    # Placeholder simple
    
    context = (
        f"No local relevant document found. "
        f"Web search sould be performed for: {question}"
    )
    
    return {
        "context": context,
        "documents": []
    }
    

# Concevoir la reponse

def generate_node(state):
    question = state["question"]
    context = state["context"]

    prompt = f"""
Answer the question using only the context.

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    return {
        "answer": response.content,
        "attempts": state.get("attempts", 0) + 1
    }


def evaluation_answer_node(state):
    print("Evaluating answer ...")
    question = state["question"]
    context = state["context"]
    answer = state["answer"]
    
    prompt = f"""
You are an evaluator for a RAG system.

Evaluation the generated answer.

Question:
{question}

Context:
{context}

Generated answer:
{answer}

Check:
1. Is the answer grounded in the context?
2. Does the answer answer the question?
3. Does the answer contain hallucinated information?

Return exactly one of these decisions:
accept
retry
web_search

Use:
- accept if the answer is correct and grounded.
- retry if the answer is incomplete but the context is useful.
- web_search: if the context is insufficent or irrelevant. 
"""

    response = llm.invoke(prompt)
    evaluation = response.content.strip().lower()
    
    if "web" in evaluation:
        decision = "web_search"
    elif "retry" in evaluation:
        decision = "retry"
    else:
        decision = "accept"
        
    return {
        "evaluation": response.content,
        "decision": decision
    }
        