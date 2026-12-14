
import ollama


MODEL_NAME = "qwen2.5-coder:7b"


def ask_llm(question: str) -> str:
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
        {
        "role": "system",
        "content": (
            "You are an expert AI engineering tutor. "
            "Give accurate, direct and beginner-friendly explanations. "
            "When asked for a definition, define the concept itself. "
            "Follow the requested answer length."
            )
        },
    {
        "role": "user",
        "content": question
    }
]
    )

    return response.message.content


if __name__ == "__main__":
    question = input("Ask the LLM: ")

    answer = ask_llm(question)

    print("\nLLM Response:")
    print(answer)
