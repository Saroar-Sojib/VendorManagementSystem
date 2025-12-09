from fastapi import APIRouter

from app.modules.users.routes.user_routes import router as user_router
from app.s3_bucket.routes.s3_file_upload_api import router as s3_router
from app.modules.vendors.routes.vendor_routes import router as vendor_router

api_router = APIRouter()
api_router.include_router(user_router, prefix="/users", tags=["Users"])
api_router.include_router(vendor_router)
api_router.include_router(s3_router, tags=["S3Bucket"])
