
from langchain_core.output_parsers import StrOutputParser

from llm_playground.prompts import (
    create_chat_prompt,
    create_learning_prompt
)


def create_chat_chain(model):
    prompt = create_chat_prompt()

    chain = (
        prompt
        | model
        | StrOutputParser()
    )

    return chain


def create_learning_chain(model):
    prompt = create_learning_prompt()

    chain = (
        prompt
        | model
        | StrOutputParser()
    )

    return chain
