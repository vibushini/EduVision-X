import re


# Sensitive information patterns
PRIVACY_PATTERNS = [

    # Email addresses
    (
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        "[EMAIL REDACTED]",
    ),

    # PAN numbers
    (
        r"\b[A-Z]{5}[0-9]{4}[A-Z]\b",
        "[PAN REDACTED]",
    ),

    # Aadhaar-like numbers
    (
        r"(?<!\d)[2-9]\d{3}[ -]?\d{4}[ -]?\d{4}(?!\d)",
        "[AADHAAR REDACTED]",
    ),

    # Indian mobile numbers
    (
        r"(?<!\d)(?:\+91[ -]?|0)?[6-9]\d{4}[ -]?\d{5}(?!\d)",
        "[PHONE REDACTED]",
    ),

    # Labelled date of birth
    (
        r"(?im)\b(?:date\s+of\s+birth|dob|birth\s+date)"
        r"\s*[:=-]\s*[^\r\n]+",
        "Date of Birth: [DOB REDACTED]",
    ),

    # Labelled residential addresses
    (
        r"(?im)^\s*(?:residential\s+address|home\s+address|"
        r"permanent\s+address|current\s+address|address)"
        r"\s*[:=-]\s*[^\r\n]+",
        "Address: [ADDRESS REDACTED]",
    ),
]


def redact_sensitive_information(text: str) -> str:
    """
    Mask common sensitive information before external
    AI processing.
    """

    if not text:
        return ""

    if not isinstance(text, str):
        raise TypeError("Privacy filter requires a string.")

    filtered_text = text

    for pattern, replacement in PRIVACY_PATTERNS:

        filtered_text = re.sub(
            pattern,
            replacement,
            filtered_text,
            flags=re.IGNORECASE,
        )

    return filtered_text


def sanitize_ai_input(
    question: str,
    context: str = "",
) -> tuple[str, str]:
    """
    Filter both recruiter questions and resume context.
    """

    safe_question = redact_sensitive_information(question)
    safe_context = redact_sensitive_information(context)

    return safe_question, safe_context


def sanitize_ai_output(answer: str) -> str:
    """
    Filter common sensitive information from AI responses.
    """

    return redact_sensitive_information(answer)