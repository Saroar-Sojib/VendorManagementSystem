from sqlalchemy.orm import Session
from app.modules.vendors.models import vendor_model as models
from app.modules.vendors.schemas import vendor_schemas as schemas

def create_vendor(db: Session, vendor_in: schemas.VendorCreate):
    db_vendor = models.Vendor(**vendor_in.dict())
    db.add(db_vendor)
    db.commit()
    db.refresh(db_vendor)
    return db_vendor

def get_vendor(db: Session, vendor_id: int):
    return db.query(models.Vendor).filter(models.Vendor.id == vendor_id).first()

def get_vendor_by_user(db: Session, user_id: int):
    return db.query(models.Vendor).filter(models.Vendor.user_id == user_id).first()

def update_vendor(db: Session, vendor: models.Vendor, updates: dict):
    for key, value in updates.items():
        setattr(vendor, key, value)
    db.commit()
    db.refresh(vendor)
    return vendor

def create_document(db: Session, vendor_id: int, document: schemas.VendorDocumentCreate):
    db_doc = models.VendorDocument(vendor_id=vendor_id, **document.dict())
    db.add(db_doc)
    db.commit()
    db.refresh(db_doc)
    return db_doc

def get_documents(db: Session, vendor_id: int):
    return db.query(models.VendorDocument).filter(models.VendorDocument.vendor_id == vendor_id).all()
