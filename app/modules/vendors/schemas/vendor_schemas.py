from typing import List, Optional
from pydantic import BaseModel, EmailStr
from datetime import datetime
from app.modules.vendors.enums.vendors_enum import VendorStatus, SubscriptionPlan

class VendorDocumentBase(BaseModel):
    file_name: str
    file_url: str
    file_type: Optional[str]

class VendorDocumentCreate(VendorDocumentBase):
    pass

class VendorDocument(VendorDocumentBase):
    id: int
    uploaded_at: datetime

    model_config = {
        "from_attributes": True
    }

class VendorBase(BaseModel):
    name: str
    category: Optional[str]
    region: Optional[str]
    contact: Optional[str]
    tin: Optional[str]
    registration_number: Optional[str]

class VendorCreate(VendorBase):
    user_id: int  # Admin assigns user for vendor

class VendorUpdate(BaseModel):
    status: Optional[VendorStatus]
    subscription_plan: Optional[SubscriptionPlan]

class Vendor(VendorBase):
    id: int
    user_id: int
    status: VendorStatus
    subscription_plan: SubscriptionPlan
    documents: List[VendorDocument] = []
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }
