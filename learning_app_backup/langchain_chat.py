
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

# Load environment variables
load_dotenv()

# Initialize Gemini
model = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    temperature=0.2,
    max_tokens=500
)

# Define the system instruction
system_message = SystemMessage(
    content=(
        "You are an AI engineering tutor. "
        "Explain technical concepts clearly "
        "with beginner-friendly examples."
    )
)

# Create conversation messages
messages = [
    SystemMessage(
        content="You are a helpful AI engineering tutor."
    )
]

while True:

    question = input("\nYou: ")

    if question.lower() in ["exit", "quit"]:
        print("Chat ended.")
        break

    # Add user's message
    messages.append(
        HumanMessage(content=question)
    )

    # Get model response
    response = model.invoke(messages)

    # Add AI response to history
    messages.append(
        AIMessage(content=response.content)
    )

    print("\nAI:", response.text)

