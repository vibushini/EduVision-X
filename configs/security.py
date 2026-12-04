"""
Security configuration.

TODO: Centralize JWT, password hashing, and CORS settings.
"""

JWT_SECRET = "change-me"
JWT_ALGORITHM = "HS256"
JWT_EXPIRATION_MINUTES = 60

ALLOWED_ORIGINS = ["http://localhost:5173"]
