
import streamlit as st

from langchain_core.messages import HumanMessage, AIMessage

from llm_playground.model import get_model
from llm_playground.chains import (
    create_chat_chain,
    create_learning_chain
)
from llm_playground.schemas import StudyNote


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="LLM Playground",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 LLM Playground")
st.caption(
    "Experiment with Gemini, LangChain, prompts and structured outputs."
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# MODEL INITIALIZATION
# --------------------------------------------------

@st.cache_resource
def load_model():
    return get_model()


try:
    model = load_model()
except Exception as error:
    st.error(f"Model initialization failed: {error}")
    st.stop()


# --------------------------------------------------
# SIDEBAR SETTINGS
# --------------------------------------------------

with st.sidebar:
    st.header("⚙️ Playground Settings")

    system_prompt = st.text_area(
        "System instructions",
        value=(
            "You are a helpful AI engineering tutor. "
            "Give accurate, clear and beginner-friendly "
            "explanations with practical examples."
        ),
        height=150
    )

    st.divider()

    st.subheader("Conversation")

    if st.button("🗑️ Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.caption("Model: Gemini")
    st.caption("Framework: LangChain")


# --------------------------------------------------
# TABS
# --------------------------------------------------

chat_tab, prompt_tab, structured_tab = st.tabs([
    "💬 Chat",
    "📝 Prompt Lab",
    "📦 Structured Output"
])


# --------------------------------------------------
# CHAT TAB
# --------------------------------------------------

with chat_tab:

    st.subheader("Chat with Gemini")

    # Create LCEL chain
    chat_chain = create_chat_chain(model)

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Get user input
    user_input = st.chat_input(
        "Ask Gemini anything..."
    )

    if user_input:

        # Convert previous history to LangChain messages
        history = []

        for message in st.session_state.messages:

            if message["role"] == "user":
                history.append(
                    HumanMessage(content=message["content"])
                )

            elif message["role"] == "assistant":
                history.append(
                    AIMessage(content=message["content"])
                )

        # Save and display user message
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.markdown(user_input)

        # Generate streaming response
        with st.chat_message("assistant"):

            try:
                response = st.write_stream(
                    chat_chain.stream({
                        "system_prompt": system_prompt,
                        "history": history,
                        "input": user_input
                    })
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as error:
                st.error(f"Generation failed: {error}")


# --------------------------------------------------
# PROMPT LAB TAB
# --------------------------------------------------

with prompt_tab:

    st.subheader("Dynamic Prompt Experiments")

    st.write(
        "Experiment with different topics, knowledge levels "
        "and explanation styles."
    )

    topic = st.text_input(
        "Topic",
        placeholder="Example: Retrieval Augmented Generation"
    )

    level = st.selectbox(
        "Knowledge level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    style = st.selectbox(
        "Explanation style",
        [
            "Simple language",
            "Practical examples",
            "Technical explanation",
            "Step-by-step tutorial",
            "Python code examples"
        ]
    )

    if st.button("Generate explanation"):

        if not topic.strip():
            st.warning("Please enter a topic.")

        else:

            learning_chain = create_learning_chain(model)

            with st.spinner("Generating explanation..."):

                try:
                    response = learning_chain.invoke({
                        "topic": topic,
                        "level": level,
                        "style": style
                    })

                    st.markdown("### Generated Explanation")
                    st.markdown(response)

                except Exception as error:
                    st.error(f"Generation failed: {error}")


# --------------------------------------------------
# STRUCTURED OUTPUT TAB
# --------------------------------------------------

with structured_tab:

    st.subheader("Structured Study Note Generator")

    st.write(
        "Ask Gemini to generate a study note "
        "using a predefined Pydantic schema."
    )

    structured_topic = st.text_input(
        "Enter a topic for structured notes",
        placeholder="Example: Large Language Models",
        key="structured_topic"
    )

    if st.button("Generate structured note"):

        if not structured_topic.strip():
            st.warning("Please enter a topic.")

        else:

            try:

                structured_model = model.with_structured_output(
                    StudyNote
                )

                with st.spinner("Generating structured data..."):

                    result = structured_model.invoke(
                        f"""
                        Create a detailed study note about:
                        {structured_topic}

                        Set the difficulty to an appropriate level.
                        """
                    )

                st.success("Structured output generated!")

                st.markdown(f"### {result.topic}")
                st.markdown("**Definition**")
                st.write(result.definition)

                st.markdown("**Key points**")

                for point in result.key_points:
                    st.markdown(f"- {point}")

                st.markdown("**Practical example**")
                st.write(result.example)

                st.markdown("**Difficulty**")
                st.write(result.difficulty)

                with st.expander("View raw structured data"):
                    st.json(result.model_dump())

            except Exception as error:
                st.error(f"Structured generation failed: {error}")
