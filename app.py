import streamlit as st
import requests

st.title("Text Analyzer App")

text = st.text_area("Enter your text:")

if st.button("Analyze"):
    if text:
        response = requests.post(
            "http://127.0.0.1:8000/analyze",
            json={"text": text}
        )

        result = response.json()

        st.write("### Results:")
        st.write(f"Word Count: {result['word_count']}")
        st.write(f"Character Count: {result['character_count']}")
    else:
        st.warning("Please enter some text")