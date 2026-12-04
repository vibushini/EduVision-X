def check_ats(text: str):

    core_keywords = [

        "Python",
        "SQL",

        "Machine Learning",
        "Deep Learning",
        "NLP",

        "FastAPI",
        "PostgreSQL",

        "Git",
        "GitHub",

        "Scikit-Learn"
    ]

    bonus_keywords = [

        "TensorFlow",
        "PyTorch",

        "Docker",
        "AWS",

        "FAISS",
        "Ollama",

        "Llama3",
        "LangChain",
        "RAG"
    ]

    found_core = []
    missing_core = []

    found_bonus = []
    missing_bonus = []

    # Core Skills

    for keyword in core_keywords:

        if keyword.lower() in text.lower():

            found_core.append(
                keyword
            )

        else:

            missing_core.append(
                keyword
            )

    # Bonus Skills

    for keyword in bonus_keywords:

        if keyword.lower() in text.lower():

            found_bonus.append(
                keyword
            )

        else:

            missing_bonus.append(
                keyword
            )

    # ---------------------
    # Weighted ATS Score
    # ---------------------

    core_score = (
        len(found_core)
        /
        len(core_keywords)
    ) * 80

    bonus_score = (
        len(found_bonus)
        /
        len(bonus_keywords)
    ) * 20

    ats_score = int(
        core_score +
        bonus_score
    )

    recommendations = []

    recommendation_map = {

        "TensorFlow":
            "Add TensorFlow projects",

        "PyTorch":
            "Learn PyTorch for Deep Learning",

        "Docker":
            "Learn Docker and containerization",

        "AWS":
            "Learn AWS cloud services",

        "FAISS":
            "Add Vector Database experience",

        "LangChain":
            "Learn LangChain for AI Agents",

        "Llama3":
            "Build Local LLM Projects",

        "RAG":
            "Build Retrieval-Augmented Generation projects"
    }

    for skill in missing_bonus:

        if skill in recommendation_map:

            recommendations.append(
                recommendation_map[skill]
            )

    return {

        "ats_score": ats_score,

        "core_skills_found":
            found_core,

        "bonus_skills_found":
            found_bonus,

        "missing_core_skills":
            missing_core,

        "missing_bonus_skills":
            missing_bonus,

        "recommendations":
            recommendations
    }