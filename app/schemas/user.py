from pydantic import BaseModel
from uuid import UUID, uuid4

class UserCreate(BaseModel):
    name: str
    bio: str

class User(UserCreate):
    id: UUID