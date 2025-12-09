from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.sessions import SessionMiddleware
import os

from dotenv import load_dotenv
from app.core.config import settings
from app.api.v1.api import api_router

load_dotenv()

DEBUG = os.getenv("DEBUG", "true").lower() == "true"
app = FastAPI(title=settings.PROJECT_NAME, version="1.0.0", redirect_slashes=False)

if DEBUG:
    origins = ["*"]  # Allow all for development
else:
    origins = [
        "https://publicdomain.com",
    ]

# Set up CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API router
app.add_middleware(
    SessionMiddleware,
    secret_key=settings.SECRET_KEY
)
app.include_router(api_router, prefix=settings.API_V1_PREFIX)


@app.get("/")
async def root():
    return {
        "message": "Employee Profile Information API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
