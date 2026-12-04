import re


def build_knowledge_graph(text: str):

    graph = {
        "skills": [],
        "projects": [],
        "internships": [],
        "certifications": [],
        "education": []
    }

    lines = text.split("\n")

    # -------------------------
    # Skill Dictionary
    # -------------------------

    skill_keywords = [

        # Programming
        "Python",
        "SQL",
        "Java",
        "JavaScript",
        "C",
        "C++",

        # AI / ML
        "Machine Learning",
        "Deep Learning",
        "NLP",
        "TensorFlow",
        "PyTorch",
        "Scikit-Learn",

        # Data Science
        "Pandas",
        "NumPy",
        "Matplotlib",

        # Backend
        "FastAPI",
        "Flask",
        "Django",

        # Database
        "PostgreSQL",
        "MySQL",
        "MongoDB",

        # Cloud / DevOps
        "Docker",
        "AWS",
        "Git",
        "GitHub",

        # GenAI
        "FAISS",
        "Ollama",
        "Llama3",
        "LangChain",
        "RAG"
    ]

    # -------------------------
    # Skill Extraction
    # -------------------------

    for skill in skill_keywords:

        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(
            pattern,
            text,
            re.IGNORECASE
        ):

            graph["skills"].append(
                skill
            )

    # -------------------------
    # Line Processing
    # -------------------------

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # -------------------------
        # Projects
        # -------------------------

        project_keywords = [
            "System",
            "Website",
            "Application"
        ]

        if any(
            keyword in line
            for keyword in project_keywords
        ):

            graph["projects"].append(
                line
            )

        # -------------------------
        # Internships
        # -------------------------

        internship_keywords = [
            "Cognifyz Technologies",
            "WE TOUCH",
            "IBM Cognos"
        ]

        if any(
            keyword in line
            for keyword in internship_keywords
        ):

            graph["internships"].append(
                line
            )

        # -------------------------
        # Certifications
        # -------------------------

        certification_keywords = [
            "Udemy",
            "NPTEL",
            "Machine Learning A-Z"
        ]

        if any(
            keyword in line
            for keyword in certification_keywords
        ):

            graph["certifications"].append(
                line
            )

        # -------------------------
        # Education
        # -------------------------

        education_keywords = [
            "B.E Computer Science",
            "Artificial Intelligence and Machine Learning"
        ]

        if any(
            keyword in line
            for keyword in education_keywords
        ):

            graph["education"].append(
                line
            )

    # -------------------------
    # Remove Duplicates
    # -------------------------

    for key in graph:

        graph[key] = list(
            dict.fromkeys(
                graph[key]
            )
        )

    # -------------------------
    # Sort Skills
    # -------------------------

    graph["skills"] = sorted(
        list(
            set(
                graph["skills"]
            )
        )
    )

    return graph