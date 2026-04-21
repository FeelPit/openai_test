from fastapi import APIRouter, HTTPException
from app.schemas.user import UserCreate, User
from app.services.user_service import user_service
from app.services.search_service import search_service
from app.schemas.search import SearchRequest, SearchResponse

router = APIRouter()

@router.post("/users", response_model=User)
def create_user(user: UserCreate):
    return user_service.create_user(user)

@router.get("/users", response_model=list[User])
def get_users():
    return user_service.get_users()

@router.get("/users/{user_id}", response_model=User)
def get_user(user_id: str):
    user = user_service.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/search", response_model=SearchResponse)
def search(request: SearchRequest):
    return search_service.search(request.query)
