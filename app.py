import streamlit as st
from agent import summarize_text, generate_quiz, explain_concept
import PyPDF2

st.set_page_config(page_title="AI Study Buddy", page_icon="🧠")

st.title("Smart Study Buddy")
st.write("Your personal AI partner for learning, summarizing, and quizzing!")

option = st.sidebar.selectbox("Choose what you want to do:", 
                              ["Summarize Notes", "Generate Quiz", "Explain a Concept"])


def extract_text_from_pdf(uploaded_file):
    """Extract text from a PDF file"""
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text


if option == "Summarize Notes":
    uploaded_file = st.file_uploader("Upload your study notes (.pdf)", type=["pdf"])
    if uploaded_file:
        text = extract_text_from_pdf(uploaded_file)
        summary = summarize_text(text)
        st.subheader("Summary:")
        st.write(summary)

elif option == "Generate Quiz":
    uploaded_file = st.file_uploader("Upload content (.pdf)", type=["pdf"])
    if uploaded_file:
        text = extract_text_from_pdf(uploaded_file)
        quiz = generate_quiz(text)
        st.subheader("Quiz:")
        st.write(quiz)

elif option == "Explain a Concept":
    concept = st.text_input("Enter a topic or concept:")
    if st.button("Explain"):
        if concept:
            explanation = explain_concept(concept)
            st.subheader("Explanation:")
            st.write(explanation)
        else:
            st.warning("Please enter a concept first.")
