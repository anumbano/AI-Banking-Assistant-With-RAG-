import streamlit as st
from rag_pipeline import ask_question

st.set_page_config(
    page_title="AI Banking Assistant",
    page_icon="🏦"
)

st.title("🏦 AI Banking Assistant")

question = st.text_input(
    "Ask a banking question:"
)

if st.button("Ask"):

    if question.strip():

        with st.spinner("Searching bank documents..."):

            answer = ask_question(question)

        st.success("Answer Found")
        st.write(answer)

    else:
        st.warning("Please enter a question.")