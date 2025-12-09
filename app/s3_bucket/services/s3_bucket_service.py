import os
import boto3
import base64
import aioboto3
from datetime import datetime, timezone
from starlette.responses import JSONResponse
from botocore.exceptions import NoCredentialsError, ClientError

from dotenv import load_dotenv

load_dotenv()
session = aioboto3.Session()

s3_client = boto3.client(
    "s3",
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name=os.getenv("AWS_REGION")
)

bucket_name = os.getenv("AWS_S3_BUCKET_NAME")


async def get_pdf_base64_from_s3(object_name: str) -> dict:
    async with session.client(
            "s3",
            aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
            aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    ) as s3:
        response = await s3.get_object(Bucket=bucket_name, Key=object_name)
        pdf_bytes = await response["Body"].read()
        pdf_base64 = base64.b64encode(pdf_bytes).decode("utf-8")

        return {"filename": object_name, "base64_data": pdf_base64}


async def upload_file_in_bucket(file):
    try:
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")
        object_name = f"{timestamp}_{file.filename}"
        s3_client.upload_fileobj(
            file.file,
            bucket_name,
            object_name,
            ExtraArgs={"ContentType": file.content_type}
        )
        file_url = f"https://{bucket_name}.s3.{os.getenv('AWS_REGION')}.amazonaws.com/{object_name}"

        return {
            "filename": object_name,
            "content_type": file.content_type,
            "url": file_url
        }

    except (NoCredentialsError, ClientError) as e:
        return JSONResponse(status_code=500, content={"message": f"Failed to upload file: {str(e)}"})


async def update_file_in_bucket(old_filename, file):
    try:
        s3_client.delete_object(Bucket=bucket_name, Key=old_filename)
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")  # up to microseconds
        new_object_name = f"{timestamp}_{file.filename}"

        s3_client.upload_fileobj(
            file.file,
            bucket_name,
            new_object_name,
            ExtraArgs={"ContentType": file.content_type}
        )

        new_file_url = f"https://{bucket_name}.s3.{os.getenv('AWS_REGION')}.amazonaws.com/{new_object_name}"

        return {
            "message": "File updated successfully",
            "filename": new_object_name,
            "url": new_file_url
        }

    except ClientError as e:
        return JSONResponse(status_code=500, content={"message": f"Update failed: {str(e)}"})


async def delete_from_bucket(filename):
    try:
        s3_client.delete_object(Bucket=bucket_name, Key=filename)
        return {"message": f"{filename} deleted successfully from S3 and DB."}

    except ClientError as e:
        return JSONResponse(status_code=500, content={"message": f"Delete failed: {str(e)}"})
