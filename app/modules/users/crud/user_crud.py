from sqlalchemy.orm import Session

from app.modules.users.models.user_models import User
from app.modules.users.schemas.user_schemas import UserCreate
from app.core.security import verify_password


async def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


async def create_user(db: Session, user: UserCreate, hashed_password: str):
    db_user = User(
        email=user.email,
        full_name=user.full_name,
        username=user.username,
        hashed_password=hashed_password,
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


async def authenticate_user(db: Session, email: str, password: str):
    user = await get_user_by_email(db, email)
    if not user or not await verify_password(password, user.hashed_password):
        return None
    return user
