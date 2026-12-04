import logging

import ollama

logger = logging.getLogger(__name__)

# =====================================================
# LLM Configuration
# =====================================================

DEFAULT_MODEL = "llama3"
DEFAULT_TEMPERATURE = 0.2


def generate_response(
    prompt: str,
    system_prompt: str = "You are an AI Assistant.",
    model: str = DEFAULT_MODEL,
    temperature: float = DEFAULT_TEMPERATURE,
) -> str:
    """
    Generate a response from the Ollama LLM.

    Args:
        prompt:
            User prompt.

        system_prompt:
            System instruction for the model.

        model:
            Ollama model name.

        temperature:
            Controls response randomness.

    Returns:
        AI-generated response.
    """

    try:

        logger.info(
            "Generating LLM response using model: %s",
            model,
        )

        response = ollama.chat(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
            options={
                "temperature": temperature,
            },
        )

        logger.info(
            "LLM response generated successfully."
        )

        return response["message"]["content"]

    except Exception:

        logger.exception(
            "Failed to generate LLM response."
        )

        raise