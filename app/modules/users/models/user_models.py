from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Table
from sqlalchemy.orm import relationship

from app.db.base import Base
from app.modules.users.models.role import user_role


class User(Base):
    __tablename__ = "res_users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    full_name = Column(String(100))
    email = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    roles = relationship("Role", secondary=user_role, back_populates="users")

    def __str__(self):
        return self.email
