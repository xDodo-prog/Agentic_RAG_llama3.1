from graph import run_graph


if __name__ == "__main__":
    print("Agentic RAG with Llama 3.1 + ChromaDB")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("Question: ")

        if question.lower() in ["exit", "quit", "q"]:
            break

        result = run_graph(question)

        print("\nAnswer:")
        print(result["answer"])

        print("\nDecision:")
        print(result["decision"])

        print("\nEvaluation:")
        print(result["evaluation"])

        print("\n" + "-" * 60 + "\n")