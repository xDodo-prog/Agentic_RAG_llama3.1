from typing import TypedDict, List, Any

# State permet de definir le type de variable utilise dans chaque node


class AgentState(TypedDict):
    question: str
    route: str
    documents: List[Any]
    context: str
    answer: str
    evaluation: str
    decision: str
    attempts: int
    
