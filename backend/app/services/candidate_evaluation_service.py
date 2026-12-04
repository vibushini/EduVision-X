import logging

from backend.app.services.candidate_service import get_candidate

logger = logging.getLogger(__name__)

# =====================================================
# Evaluation Thresholds
# =====================================================

RESUME_SCORE_THRESHOLD = 80
ATS_SCORE_THRESHOLD = 70
SKILL_COUNT_THRESHOLD = 8

RESUME_SCORE_WEIGHT = 30
ATS_SCORE_WEIGHT = 30
SKILL_SCORE_WEIGHT = 30
BASE_SCORE = 10


def evaluate_candidate(
    candidate_id: int,
) -> dict:
    """
    Evaluate a candidate by fetching their stored AI evaluation JSON.
    """
    import os
    import json

    try:
        logger.info(
            "Fetching evaluation for Candidate ID=%s",
            candidate_id,
        )

        eval_path = f"uploads/evaluations/{candidate_id}.json"
        if os.path.exists(eval_path):
            with open(eval_path, "r") as f:
                return json.load(f)

        logger.warning(
            "Evaluation file not found for Candidate ID=%s",
            candidate_id,
        )
        return {
            "error": "No AI evaluation available."
        }

    except Exception:
        logger.exception(
            "Candidate evaluation retrieval failed."
        )
        return {
            "error": "No AI evaluation available."
        }