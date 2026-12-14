
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

# Check API key
if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("GOOGLE_API_KEY not found in .env file")

# Initialize Gemini
model = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    temperature=0.2,
    max_tokens=500
)

# Send a question
response = model.invoke(
    "What is Artificial Intelligence? Explain in one sentence."
)

# Display response
print("\nGemini Response:")
print(response.text)