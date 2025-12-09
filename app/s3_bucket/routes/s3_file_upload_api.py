from fastapi import APIRouter, File, UploadFile, HTTPException

from app.s3_bucket.services.s3_bucket_service import (
    upload_file_in_bucket,
    update_file_in_bucket,
    delete_from_bucket
)

router = APIRouter(prefix="/s3bucket", tags=["S3Bucket"])


@router.post("/upload/")
async def upload_file_to_s3(file: UploadFile = File(...)):
    try:
        return upload_file_in_bucket(file)

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/update/{old_filename}")
async def update_file_in_s3(old_filename: str, file: UploadFile = File(...)):
    try:
        return update_file_in_bucket(old_filename, file)

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/delete/{filename}")
async def delete_file_from_s3(filename: str):
    try:
        return delete_from_bucket(filename)

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
