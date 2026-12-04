def generate_flashcards(skills):

    flashcards = []

    flashcard_bank = {

        "Python": {
            "question": "What is Python?",
            "answer": "A high-level programming language."
        },

        "SQL": {
            "question": "What is SQL?",
            "answer": "A language used to manage relational databases."
        },

        "FastAPI": {
            "question": "What is FastAPI?",
            "answer": "A modern Python framework for APIs."
        },

        "Machine Learning": {
            "question": "What is Machine Learning?",
            "answer": "Algorithms that learn from data."
        },

        "Deep Learning": {
            "question": "What is Deep Learning?",
            "answer": "A subset of Machine Learning using neural networks."
        },

        "NLP": {
            "question": "What is NLP?",
            "answer": "Natural Language Processing deals with text and language."
        }
    }

    for skill in skills:

        if skill in flashcard_bank:

            flashcards.append(
                flashcard_bank[skill]
            )

    return flashcards