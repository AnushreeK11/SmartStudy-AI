
def get_prompt(feature, study_material):

    if feature == "Notes Summarizer":
        return f"""
        Summarize the following study material.
        Use simple English.
        Include important headings and key points.
        Do not miss important information.

        Study Material:
        {study_material}
        """

    elif feature == "Explain Simply":
        return f"""
        Explain the following topic as if teaching a beginner.
        Use simple English, examples, and easy explanations.
        Avoid difficult technical words.

        Topic:
        {study_material}
        """

    
    
    
    elif feature == "Quiz Generator":
        return f"""
        Create a quiz based on the following study material.

        Generate exactly 5 multiple-choice questions:
        - 2 Easy questions
        - 2 Medium questions
        - 1 Difficult question

        Each question must have exactly 4 options.

        Return the result in valid JSON format only.
        Do not include markdown, code fences, or extra text.

        Follow this exact structure:

        {{
            "questions": [
                {{
                    "question": "Write the question here",
                    "options": {{
                        "A": "First option",
                        "B": "Second option",
                        "C": "Third option",
                        "D": "Fourth option"
                    }},
                    "correct_answer": "A",
                    "explanation": "Explain why this answer is correct",
                    "difficulty": "Easy"
                }}
            ]
        }}

        Important:
        - The correct_answer must be only A, B, C, or D.
        - Make sure the correct answer matches one of the options.
        - Include all 5 questions.
        - Return valid JSON only.

        Study material:
        {study_material}
        """

