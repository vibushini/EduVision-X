"""
Application-wide constants used across EduVision-X.
"""

# ==============================
# Resume Score Thresholds
# ==============================

EXCELLENT_SCORE = 90
GOOD_SCORE = 80
AVERAGE_SCORE = 70
PASS_SCORE = 60

# ==============================
# ATS Threshold
# ==============================

ATS_PASS_SCORE = 75

# ==============================
# Candidate Status
# ==============================

STATUS_PENDING = "Pending"
STATUS_INTERVIEW = "Interview"
STATUS_SELECTED = "Selected"
STATUS_REJECTED = "Rejected"

# ==============================
# AI Recommendation Messages
# ==============================

RECOMMEND_HIGH = (
    "Highly Recommended for Hiring. Excellent technical profile with strong project experience."
)

RECOMMEND_GOOD = (
    "Recommended for Technical Interview. Candidate has good technical skills and project experience."
)

RECOMMEND_AVERAGE = (
    "Potential Candidate. Consider additional technical assessment before proceeding."
)

RECOMMEND_LOW = (
    "Needs Skill Improvement before recruitment."
)