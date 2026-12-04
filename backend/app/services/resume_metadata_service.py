import re


EDUCATION_KEYWORDS = [
    "B.Tech",
    "B.E",
    "M.Tech",
    "M.E",
    "B.Sc",
    "M.Sc",
    "BCA",
    "MCA",
    "Bachelor",
    "Master",
    "Degree",
]

PROJECT_KEYWORDS = [
    "project",
    "projects",
]

INTERNSHIP_KEYWORDS = [
    "internship",
    "intern",
    "industrial training",
]

CERTIFICATION_KEYWORDS = [
    "certification",
    "certificate",
    "certified",
]

EXPERIENCE_KEYWORDS = [
    "experience",
    "worked",
    "employee",
]


def extract_metadata(text: str):
    """
    Extract resume metadata using keyword and regex matching.
    """

    lower_text = text.lower()

    education = []
    projects = []
    internships = []
    certifications = []
    experience = []

    # -------------------------
    # Education
    # -------------------------

    for keyword in EDUCATION_KEYWORDS:

        pattern = re.compile(
            rf".*{re.escape(keyword)}.*",
            re.IGNORECASE,
        )

        education.extend(pattern.findall(text))

    education = list(dict.fromkeys(education))

    # -------------------------
    # Projects
    # -------------------------

    for keyword in PROJECT_KEYWORDS:

        pattern = re.compile(
            rf".*{re.escape(keyword)}.*",
            re.IGNORECASE,
        )

        projects.extend(pattern.findall(text))

    projects = list(dict.fromkeys(projects))

    # -------------------------
    # Internship
    # -------------------------

    for keyword in INTERNSHIP_KEYWORDS:

        pattern = re.compile(
            rf".*{re.escape(keyword)}.*",
            re.IGNORECASE,
        )

        internships.extend(pattern.findall(text))

    internships = list(dict.fromkeys(internships))

    # -------------------------
    # Certification
    # -------------------------

    for keyword in CERTIFICATION_KEYWORDS:

        pattern = re.compile(
            rf".*{re.escape(keyword)}.*",
            re.IGNORECASE,
        )

        certifications.extend(pattern.findall(text))

    certifications = list(dict.fromkeys(certifications))

    # -------------------------
    # Experience
    # -------------------------

    for keyword in EXPERIENCE_KEYWORDS:

        pattern = re.compile(
            rf".*{re.escape(keyword)}.*",
            re.IGNORECASE,
        )

        experience.extend(pattern.findall(text))

    experience = list(dict.fromkeys(experience))

    return {

        "education": education,

        "projects": projects,

        "internships": internships,

        "certifications": certifications,

        "experience": experience,
    }