# LLM Playground

An interactive LLM experimentation application built using
Python, LangChain, Google Gemini and Streamlit.

## Features

- Gemini API integration
- LangChain chat models
- LCEL pipelines
- Conversation history
- Dynamic prompt templates
- Streaming responses
- Pydantic structured outputs
- Interactive Streamlit interface

## Tech Stack

- Python
- LangChain
- LangChain Google GenAI
- Google Gemini API
- Pydantic
- Streamlit

## Installation

Clone the repository and navigate to the project folder.

Create a virtual environment:

python -m venv .venv

Activate it on Windows:

.venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt

Create a .env file and configure:

GOOGLE_API_KEY=your_api_key
GEMINI_MODEL=gemini-3.8-flash

Run the application:

streamlit run app.py

## Architecture

User Interface (Streamlit)
|
v
LangChain LCEL
|
v
Prompt Templates
|
v
Gemini Chat Model
|
v
Generated Response
