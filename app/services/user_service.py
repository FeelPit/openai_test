from uuid import UUID, uuid4
from app.schemas.user import UserCreate, User
from app.services.vector_store import vector_store

class UserService:
    def __init__(self):
        self.users = []
    
    def create_user(self, user_data: UserCreate) -> User:
        user = User(id=uuid4(), **user_data.dict())
        self.users.append(user)

        vector_store.add(
            text=user.bio,
            metadata={"user_id": str(user.id)}
        )
        
        return user
    
    def get_users(self):
        return self.users
    
    def get_user(self, user_id: str):
        try:
            uid = UUID(user_id)
        except ValueError:
            return None
        for user in self.users:
            if user.id == uid:
                return user
        return None

user_service = UserService()