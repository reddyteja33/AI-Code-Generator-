"""Streamlit front end for the AI-Based Code Generator."""

import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

from core import SUPPORTED_LANGUAGES, build_generation_prompt, build_revision_prompt

load_dotenv()

st.set_page_config(
    page_title="AI Code Generator",
    page_icon="💻",
    layout="wide",
)

st.title("💻 AI-Based Code Generator")
st.caption("Turn natural-language programming requirements into code, explanations, examples, and complexity analysis.")

with st.sidebar:
    st.header("Settings")
    api_key = st.text_input(
        "Gemini API key",
        value=os.getenv("GEMINI_API_KEY", ""),
        type="password",
        help="Get an API key from Google AI Studio. Your key is used for this session and is not displayed.",
    )
    model_name = st.text_input(
        "Gemini model",
        value=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
        help="Use a model name enabled for your Gemini API key. You can change this if the model is unavailable.",
    )
    st.caption("Your API key is not saved by this app. For a local project, you can also put it in a .env file.")

st.subheader("1. Describe what your program should do")
with st.form("generation_form"):
    requirement = st.text_area(
        "Programming requirement",
        placeholder="Example: Generate a Python program to find the second-largest distinct element in an array.",
        height=120,
    )
    language = st.selectbox("Choose a programming language", SUPPORTED_LANGUAGES)
    submitted = st.form_submit_button("✨ Generate code", type="primary", use_container_width=True)

if "answer" not in st.session_state:
    st.session_state.answer = ""
if "requirement" not in st.session_state:
    st.session_state.requirement = ""
if "language" not in st.session_state:
    st.session_state.language = "Python"


def ask_gemini(prompt: str) -> str:
    """Send a prompt to Gemini and return generated text."""
    client = genai.Client(api_key=api_key.strip())
    response = client.models.generate_content(model=model_name.strip(), contents=prompt)
    answer = getattr(response, "text", None)
    if not answer:
        raise RuntimeError("Gemini returned an empty response. Try again with a clearer requirement.")
    return answer


if submitted:
    if not requirement.strip():
        st.warning("Please enter a programming requirement first.")
    elif not api_key.strip():
        st.error("Gemini API key is missing. Enter it in the Settings section on the left.")
    elif not model_name.strip():
        st.error("Enter a Gemini model name in Settings.")
    else:
        try:
            with st.spinner("Understanding your requirement and generating the solution..."):
                prompt = build_generation_prompt(requirement, language)
                st.session_state.answer = ask_gemini(prompt)
                st.session_state.requirement = requirement.strip()
                st.session_state.language = language
        except Exception as exc:
            st.error(f"Could not generate the solution: {exc}")
            st.info("Check your internet connection, API key, API quota, and model name, then try again.")

if st.session_state.answer:
    st.divider()
    st.subheader("2. Generated solution")
    st.markdown(st.session_state.answer)
    st.download_button(
        "⬇️ Download explanation as Markdown",
        data=st.session_state.answer,
        file_name="generated_solution.md",
        mime="text/markdown",
    )

    st.subheader("3. Modify the code using another prompt")
    with st.form("revision_form"):
        change_request = st.text_area(
            "What would you like to change?",
            placeholder="Example: Modify the program to accept input from the keyboard and handle duplicate values.",
            height=90,
        )
        revise = st.form_submit_button("🔄 Update code", use_container_width=True)

    if revise:
        if not change_request.strip():
            st.warning("Describe the change you want first.")
        elif not api_key.strip():
            st.error("Enter your Gemini API key in Settings.")
        else:
            try:
                with st.spinner("Updating the solution..."):
                    revision_prompt = build_revision_prompt(
                        st.session_state.requirement,
                        st.session_state.language,
                        st.session_state.answer,
                        change_request,
                    )
                    st.session_state.answer = ask_gemini(revision_prompt)
                st.rerun()
            except Exception as exc:
                st.error(f"Could not update the solution: {exc}")
                st.info("Check your API key, model name, internet connection, and API quota.")

st.divider()
st.caption("Learning note: Always review AI-generated code and test it with normal, boundary, and invalid inputs before using it in a real project.")
