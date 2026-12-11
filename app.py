
import json
import re
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai
from prompts import get_prompt
from pypdf import PdfReader


# Page settings
st.set_page_config(
    page_title="SmartStudy AI",
    page_icon="📚",
    layout="wide"
)

# Load API key
load_dotenv(override=True)
api_key = os.getenv("GEMINI_API_KEY", "").strip()

if not api_key:
    st.error("Gemini API key not found. Please check your .env file.")
    st.stop()

# Configure Gemini
client = genai.Client(api_key=api_key)

# Custom application design
st.markdown("""
<style>

/* Main background */
.stApp,
[data-testid="stAppViewContainer"] {
    background-color: #F5F8FF;
    color: #1E293B;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #E8F0FE;
    border-right: 1px solid #D6E3F5;
}

/* Headings */
h1, h2, h3 {
    color: #173B70 !important;
}

/* Normal text */
p, label, li {
    color: #334155;
}

/* Text areas */
.stTextArea textarea {
    background-color: white !important;
    color: #1E293B !important;
    border: 1px solid #CBD5E1;
    border-radius: 10px;
}

/* Text area placeholder */
.stTextArea textarea::placeholder {
    color: #64748B !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: white;
    border-radius: 10px;
    padding: 12px;
}

[data-testid="stFileUploaderDropzone"] {
    background-color: #FFFFFF !important;
    border: 1px dashed #93B4E8 !important;
}

[data-testid="stFileUploaderDropzone"] * {
    color: #334155 !important;
}

/* Buttons */
.stButton > button {
    background-color: #2563EB;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #1D4ED8;
    color: white;
    border: none;
}

/* Download button */
.stDownloadButton > button {
    background-color: #0F766E;
    color: white;
    border-radius: 10px;
}

/* Information message */
[data-testid="stAlert"] {
    background-color: #E0EDFF;
    border-radius: 10px;
}

[data-testid="stAlert"] p {
    color: #173B70 !important;
}

</style>
""", unsafe_allow_html=True)


# Application heading
st.title("📚 SmartStudy AI")
st.subheader("Your Personal AI Learning Assistant")

st.write(
    "Learn smarter with AI. Summarize notes, understand difficult "
    "topics and prepare for exams."
)

st.divider()


# Sidebar navigation
st.sidebar.title("Navigation")

feature = st.sidebar.selectbox(
    "Choose a Feature",
    [
        "Home",
        "Notes Summarizer",
        "Explain Simply",
        "Quiz Generator",
        "Ask AI",
        "Important Points"
    ]
)


# HOME PAGE
if feature == "Home":

    st.header("Welcome to SmartStudy AI! 👋")

    st.write("Your personal AI-powered study partner.")
    st.write("Choose a tool below to make your learning easier.")

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 📝 Notes Summarizer")
        st.write(
            "Convert lengthy study notes into simple summaries."
        )

    with col2:
        st.markdown("### 💡 Explain Simply")
        st.write(
            "Understand difficult concepts with easy explanations."
        )

    with col3:
        st.markdown("### ❓ Quiz Generator")
        st.write(
            "Create practice questions to test your knowledge."
        )

    col4, col5 = st.columns(2)

    with col4:
        st.markdown("### 🤖 Ask AI")
        st.write(
            "Ask questions and get helpful answers."
        )

    with col5:
        st.markdown("### ⭐ Important Points")
        st.write(
            "Extract key points for quick exam revision."
        )

    st.divider()

    st.markdown("""
<div style="
    background-color: #E0EDFF;
    color: #173B70;
    padding: 18px;
    border-radius: 12px;
    border-left: 5px solid #2563EB;
    font-size: 16px;
    font-weight: 500;
">
    📚 Tip: Select any feature from the Navigation menu
    to get started with your learning!
</div>
""", unsafe_allow_html=True)


# FEATURE PAGES
else:

    st.header(feature)

    st.write(
        "Upload your study notes or enter your material below "
        "to get started."
    )

    # PDF uploader
    uploaded_file = st.file_uploader(
        "Upload your study notes (PDF)",
        type=["pdf"]
    )

    pdf_text = ""

    if uploaded_file is not None:

        try:
            reader = PdfReader(uploaded_file)

            pdf_text = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

            if pdf_text.strip():

                st.success(
                    "PDF uploaded and text extracted successfully!"
                )

                st.text_area(
                    "Extracted PDF Text",
                    value=pdf_text,
                    height=150
                )

            else:
                st.warning(
                    "No readable text found in this PDF."
                )

        except Exception as e:
            st.error(f"Could not read the PDF: {e}")

    # Manual input
    study_material = st.text_area(
        "Or enter your study material or question:",
        height=150,
        placeholder="Type or paste your study material here..."
    )

    # Choose PDF text or manual input
    if pdf_text.strip():
        final_material = pdf_text
    else:
        final_material = study_material

    # Generate response
    
# Store quiz information between Streamlit reruns
st.session_state.setdefault("quiz_data", None)
st.session_state.setdefault("quiz_index", 0)
st.session_state.setdefault("quiz_answers", {})
st.session_state.setdefault("quiz_submitted", False)

if st.button("Generate", type="primary"):

    if not final_material.strip():

        st.warning(
            "Please enter some study material or upload a readable PDF."
        )

    else:

        with st.spinner("SmartStudy AI is thinking..."):

            try:

                prompt = get_prompt(
                    feature,
                    final_material
                )

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                if response.text:

                    # Special handling for Quiz Generator
                    if feature == "Quiz Generator":

                        quiz_text = response.text.strip()

                        # Extract JSON if AI adds extra formatting
                        start = quiz_text.find("{")
                        end = quiz_text.rfind("}")

                        if start == -1 or end == -1:
                            raise ValueError("Invalid quiz format.")

                        quiz_json = json.loads(
                            quiz_text[start:end + 1]
                        )

                        questions = quiz_json.get("questions", [])

                        if not questions:
                            raise ValueError("No questions found.")

                        st.session_state.quiz_data = quiz_json
                        st.session_state.quiz_index = 0
                        st.session_state.quiz_answers = {}
                        st.session_state.quiz_submitted = False

                        st.success("Your quiz is ready!")

                        st.rerun()

                    # Normal handling for the other four features
                    else:

                        st.success("Your response is ready!")

                        with st.container(border=True):

                            st.markdown("### 📖 Your AI-Generated Result")

                            st.markdown(response.text)

                            st.divider()

                            st.download_button(
                                label="📥 Download Result",
                                data=response.text,
                                file_name=f"{feature.lower().replace(' ', '_')}.txt",
                                mime="text/plain"
                            )

                else:

                    st.warning(
                        "The AI did not return a response. Please try again."
                    )

            except Exception as e:

                st.error("Something went wrong.")
                st.write(str(e))


# Interactive Quiz Display
if feature == "Quiz Generator" and st.session_state.quiz_data:

    questions = st.session_state.quiz_data["questions"]

    index = st.session_state.quiz_index

    question = questions[index]

    st.divider()

    st.markdown("## 📝 Interactive Quiz")

    st.progress((index + 1) / len(questions))

    st.caption(
        f"Question {index + 1} of {len(questions)}"
    )

    st.markdown(f"### {question['question']}")

    st.caption(f"Difficulty: {question['difficulty']}")

    selected_answer = st.radio(
        "Choose your answer:",
        options=list(question["options"].keys()),
        format_func=lambda key: (
            f"{key}) {question['options'][key]}"
        ),
        key=f"quiz_option_{index}"
    )

    if not st.session_state.quiz_submitted:

        if st.button("Submit Answer"):

            st.session_state.quiz_answers[index] = selected_answer

            st.session_state.quiz_submitted = True

            st.rerun()

    else:

        correct_answer = question["correct_answer"]

        if selected_answer == correct_answer:

            st.success("Correct answer! 🎉")

        else:

            st.error(
                f"Incorrect! The correct answer is {correct_answer}."
            )

        st.info(
            f"Explanation: {question['explanation']}"
        )

        if index < len(questions) - 1:

            if st.button("Next Question"):

                st.session_state.quiz_index += 1

                st.session_state.quiz_submitted = False

                st.rerun()

        else:

            score = sum(
                1 for i, q in enumerate(questions)
                if st.session_state.quiz_answers.get(i)
                == q["correct_answer"]
            )

            st.success(
                f"🎯 Quiz Completed! Your Score: {score}/{len(questions)}"
            )

            if st.button("Restart Quiz"):

                st.session_state.quiz_data = None
                st.session_state.quiz_index = 0
                st.session_state.quiz_answers = {}
                st.session_state.quiz_submitted = False

                st.rerun()
