def recommend_careers(skills):

    careers = []

    if "Python" in skills:
        careers.append("Python Developer")

    if "Machine Learning" in skills:
        careers.append("Machine Learning Engineer")

    if "NLP" in skills:
        careers.append("NLP Engineer")

    if "Deep Learning" in skills:
        careers.append("AI Engineer")

    if "SQL" in skills:
        careers.append("Data Analyst")

    return careers