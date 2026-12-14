
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# Initialize Gemini
model = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    max_tokens=500
)

# Create a reusable prompt template
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an AI engineering tutor. "
        "Explain concepts clearly using practical examples."
    ),
    (
        "human",
        "Explain {topic} to a {level} student. "
        "Use {style}."
    )
])

# Supply dynamic values
    
topic = input("Enter a topic: ")
level = input("Enter your knowledge level: ")
style = input("Preferred explanation style: ")

formatted_messages = prompt.format_messages(
    topic=topic,
    level=level,
    style=style
)

response = model.invoke(formatted_messages)

print("\nAI Tutor:")
print(response.text)

