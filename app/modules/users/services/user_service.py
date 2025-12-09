from starlette.responses import JSONResponse

from app.modules.users.crud import user_crud as crud
from app.core.security import (
    get_password_hash,
    create_access_token,
    create_refresh_token
)


async def sign_up_for_user(db, user):
    existing_user = await crud.get_user_by_email(db, email=user.email)

    if existing_user:
        return JSONResponse(status_code=400, content={"message": "Email already exists"})

    try:
        hashed_password = await get_password_hash(user.password)
        created_user = await crud.create_user(db=db, user=user, hashed_password=hashed_password)
        return created_user

    except Exception as error:
        return JSONResponse(status_code=400, content=str(error))


async def login_for_user(db, user):
    db_user = await crud.authenticate_user(db, email=user.email, password=user.password)

    if not db_user:
        return JSONResponse(status_code=401, content={"message": "Invalid credentials"})

    token = await create_access_token({"sub": db_user.email})
    refresh_token = await create_refresh_token({"sub": db_user.email})

    return {"access_token": token, "refresh_token": refresh_token, "token_type": "bearer"}

