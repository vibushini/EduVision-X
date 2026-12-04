def generate_quiz(skills):

    quiz_bank = {

        "Python": [
            "What is a list in Python?",
            "What is OOP?",
            "Difference between List and Tuple?"
        ],

        "SQL": [
            "What is Primary Key?",
            "Difference between DELETE and TRUNCATE?",
            "What is JOIN?"
        ],

        "Machine Learning": [
            "What is supervised learning?",
            "What is overfitting?",
            "Difference between classification and regression?"
        ],

        "Deep Learning": [
            "What is a Neural Network?",
            "What is Backpropagation?",
            "What is CNN?"
        ],

        "FastAPI": [
            "What is FastAPI?",
            "What is Dependency Injection?",
            "What is JWT Authentication?"
        ],

        "NLP": [
            "What is Tokenization?",
            "What is Stemming?",
            "What is Lemmatization?"
        ]
    }

    questions = []

    for skill in skills:

        if skill in quiz_bank:

            questions.extend(
                quiz_bank[skill]
            )

    return questions