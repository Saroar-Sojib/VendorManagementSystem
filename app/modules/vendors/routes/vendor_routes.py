from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.modules.vendors.schemas import vendor_schemas as schemas
from app.modules.vendors.crud import vendor_crud as crud
from app.s3_bucket.services.s3_bucket_service import upload_file_in_bucket

router = APIRouter(prefix="/vendors", tags=["Vendors"])

@router.post("/", response_model=schemas.Vendor)
def create_vendor(vendor_in: schemas.VendorCreate, db: Session = Depends(get_db)):
    return crud.create_vendor(db, vendor_in)

@router.get("/{vendor_id}", response_model=schemas.Vendor)
def get_vendor(vendor_id: int, db: Session = Depends(get_db)):
    return crud.get_vendor(db, vendor_id)

@router.patch("/{vendor_id}", response_model=schemas.Vendor)
def update_vendor(vendor_id: int, updates: schemas.VendorUpdate, db: Session = Depends(get_db)):
    vendor = crud.get_vendor(db, vendor_id)
    return crud.update_vendor(db, vendor, updates.dict(exclude_unset=True))

@router.post("/{vendor_id}/documents", response_model=schemas.VendorDocument)
async def upload_vendor_document(vendor_id: int, file: UploadFile = File(...), db: Session = Depends(get_db)):
    converted_file = await upload_file_in_bucket(file)
    doc_in = schemas.VendorDocumentCreate(file_name=converted_file.filename, file_url=converted_file.url, file_type=converted_file.content_type)
    return crud.create_document(db, vendor_id, doc_in)

@router.get("/{vendor_id}/documents", response_model=List[schemas.VendorDocument])
def list_vendor_documents(vendor_id: int, db: Session = Depends(get_db)):
    return crud.get_documents(db, vendor_id)
