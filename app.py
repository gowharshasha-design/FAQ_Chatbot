import streamlit as st

st.title("FAQ Chatbot")

faqs = {
    "What is AI?": "AI stands for Artificial Intelligence.",
    "What is Python?": "Python is a popular programming language.",
    "What is Machine Learning?": "Machine Learning allows computers to learn from data.",
    "What is Streamlit?": "Streamlit is a Python library used to build web apps."
}

question = st.selectbox("Choose a question", list(faqs.keys()))

if st.button("Get Answer"):
    st.success(faqs[question])