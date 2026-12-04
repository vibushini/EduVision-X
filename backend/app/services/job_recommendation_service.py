def recommend_jobs(graph):

    skills = graph.get(
        "skills",
        []
    )

    jobs = []

    # AI Engineer

    ai_score = 0

    if "Python" in skills:
        ai_score += 25

    if "Machine Learning" in skills:
        ai_score += 25

    if "Deep Learning" in skills:
        ai_score += 25

    if "NLP" in skills:
        ai_score += 25

    jobs.append({
        "role": "AI Engineer",
        "match_score": ai_score
    })

    # ML Engineer

    ml_score = 0

    if "Python" in skills:
        ml_score += 30

    if "Machine Learning" in skills:
        ml_score += 40

    if "Scikit-Learn" in skills:
        ml_score += 30

    jobs.append({
        "role": "Machine Learning Engineer",
        "match_score": ml_score
    })

    # NLP Engineer

    nlp_score = 0

    if "Python" in skills:
        nlp_score += 30

    if "NLP" in skills:
        nlp_score += 40

    if "Deep Learning" in skills:
        nlp_score += 30

    jobs.append({
        "role": "NLP Engineer",
        "match_score": nlp_score
    })

    # Data Analyst

    da_score = 0

    if "Python" in skills:
        da_score += 40

    if "SQL" in skills:
        da_score += 40

    if "PostgreSQL" in skills:
        da_score += 20

    jobs.append({
        "role": "Data Analyst",
        "match_score": da_score
    })

    jobs.sort(
        key=lambda x: x["match_score"],
        reverse=True
    )

    return jobs