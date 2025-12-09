from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Enum, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.base import Base
from app.modules.users.models.user_models import User
from app.modules.vendors.enums.vendors_enum import VendorStatus, SubscriptionPlan

class Vendor(Base):
    __tablename__ = "vendors"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("res_users.id"), unique=True, nullable=False)
    name = Column(String(150), nullable=False)
    category = Column(String(100))
    region = Column(String(100))
    contact = Column(String(50))
    tin = Column(String(50))
    registration_number = Column(String(50))
    status = Column(Enum(VendorStatus), default=VendorStatus.PENDING)
    subscription_plan = Column(Enum(SubscriptionPlan), default=SubscriptionPlan.TRIAL)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    user = relationship("User", backref="vendor_profile")
    documents = relationship("VendorDocument", back_populates="vendor")


class VendorDocument(Base):
    __tablename__ = "vendor_documents"

    id = Column(Integer, primary_key=True, index=True)
    vendor_id = Column(Integer, ForeignKey("vendors.id"))
    file_name = Column(String, nullable=False)
    file_url = Column(String, nullable=False)
    file_type = Column(String)
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())

    vendor = relationship("Vendor", back_populates="documents")
