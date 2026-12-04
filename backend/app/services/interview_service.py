def generate_interview_questions(text: str):

    questions = []

    if "Machine Learning" in text:

        questions.append(
            "Explain Machine Learning and its applications."
        )

    if "NLP" in text:

        questions.append(
            "What is Natural Language Processing?"
        )

    if "FastAPI" in text:

        questions.append(
            "Why did you choose FastAPI for your project?"
        )

    if "Flask" in text:

        questions.append(
            "Compare Flask and FastAPI."
        )

    if "Internship" in text:

        questions.append(
            "Describe your internship experience."
        )

    if "Project" in text:

        questions.append(
            "Explain your most challenging project."
        )

    questions.extend([
        "Tell me about yourself.",
        "What are your strengths?",
        "Where do you see yourself in five years?"
    ])

    return {
        "questions": questions
    }