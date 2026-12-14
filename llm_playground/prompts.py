
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)


def create_chat_prompt():
    return ChatPromptTemplate.from_messages([
        (
            "system",
            "{system_prompt}"
        ),
        MessagesPlaceholder(
            variable_name="history"
        ),
        (
            "human",
            "{input}"
        )
    ])


def create_learning_prompt():
    return ChatPromptTemplate.from_messages([
        (
            "system",
            "You are an experienced AI engineering tutor. "
            "Explain concepts accurately and clearly."
        ),
        (
            "human",
            """
            Topic: {topic}

            Knowledge level: {level}

            Explanation style: {style}

            Explain the topic according to these requirements.
            Include a practical example where useful.
            """
        )
    ])
