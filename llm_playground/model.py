
from langchain_google_genai import ChatGoogleGenerativeAI

from llm_playground.config import (
    GEMINI_MODEL,
    MAX_OUTPUT_TOKENS,
    validate_config
)


def get_model():
    validate_config()

    model = ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        max_tokens=MAX_OUTPUT_TOKENS
    )

    return model
