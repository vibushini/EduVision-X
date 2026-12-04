"""
Router: users

TODO: Define API endpoints for users.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/")
async def list_users():
    """TODO: Implement listing endpoint for users."""
    return {"message": "users router placeholder"}


@router.get("/{item_id}")
async def get_users_item(item_id: str):
    """TODO: Implement retrieval endpoint for a single users item."""
    return {"id": item_id, "message": "users detail placeholder"}
