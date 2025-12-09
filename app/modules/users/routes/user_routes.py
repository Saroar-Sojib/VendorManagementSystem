import logging
from sqlalchemy.orm import Session
from starlette.responses import JSONResponse
from fastapi.security import OAuth2PasswordBearer
from fastapi import APIRouter, Depends, status, HTTPException

from app.db.session import get_db
from app.core.security import verify_token
from app.modules.users.schemas import user_schemas as schemas
from app.modules.users.services.user_service import sign_up_for_user, login_for_user

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


@router.post("/signup", response_model=schemas.UserResponse)
async def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
    try:
        return await sign_up_for_user(db, user)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/signin")
async def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    try:
        return await login_for_user(db, user)

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/protected")
async def protected_route(user_data: dict = Depends(verify_token)):
    return {"message": "Access granted", "user": user_data}


@router.post("/logout", status_code=status.HTTP_200_OK)
def logout():
    return JSONResponse(status_code=200, content={"message": "Logged out successfully"})
