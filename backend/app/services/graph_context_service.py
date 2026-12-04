def graph_to_context(graph):

    context = ""

    context += (
        f"Skills: "
        f"{', '.join(graph['skills'])}\n\n"
    )

    context += (
        f"Projects: "
        f"{', '.join(graph['projects'])}\n\n"
    )

    context += (
        f"Internships: "
        f"{', '.join(graph['internships'])}\n\n"
    )

    context += (
        f"Certifications: "
        f"{', '.join(graph['certifications'])}\n\n"
    )

    context += (
        f"Education: "
        f"{', '.join(graph['education'])}\n\n"
    )

    return context