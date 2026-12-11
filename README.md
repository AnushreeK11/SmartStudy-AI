# SmartStudy AI – An Intelligent Learning Assistant

## About the Project
SmartStudy AI is an AI-powered learning assistant developed to help students understand and revise their study materials easily.

It uses Google Gemini AI to generate summaries, simple explanations, quizzes, answers, and important points from the provided study material.

## Features
- **Notes Summarizer:** Converts lengthy notes into short summaries.
- **Explain Simply:** Explains difficult topics in simple language.
- **Quiz Generator:** Generates five multiple-choice questions with different difficulty levels and automatic scoring.
- **Ask AI:** Answers questions based on the provided study material.
- **Important Points:** Extracts key information from the content.
- **PDF Upload:** Extracts text from uploaded PDF files.
- **Download Results:** Allows users to download generated content.

## Technologies Used
- Python
- Streamlit
- Google Gemini API
- Google GenAI
- python-dotenv
- pypdf
- JSON

## How to Run the Project

1. Clone or download this repository.
2. Install the required libraries:

   `pip install -r requirements.txt`

3. Create a `.env` file in the project folder and add your Gemini API key:

   `GEMINI_API_KEY=your_api_key`

4. Run the application:

   `streamlit run app.py`

## Project Purpose
The main aim is to make learning easier, save students' time, and support effective revision using Artificial Intelligence.

## Developed As
A project developed during a one-month online internship in AI and Prompt Engineering through VaultofCodes (05 November 2026 – 04 December 2026).
## Application Screenshots

### Home Page
![Home Page](screenshots/home.png)

### Home Page Features
![Home Features](screenshots/home-features.png)

### Navigation
![Navigation](screenshots/navigation.png)

### Notes Summarizer
![Notes Summarizer](screenshots/summarizer-1.png)

![Notes Summarizer Output](screenshots/summarizer-2.png)

![Notes Summarizer Example](screenshots/summarizer-3.png)

### Quiz Generator
![Quiz Generator](screenshots/quiz.png)