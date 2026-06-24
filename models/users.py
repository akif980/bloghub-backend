from sqlalchemy import Column, Integer, String, Text, ForeignKey, Boolean,DateTime
from sqlalchemy.orm import relationship
from db.database import Base
from datetime import datetime


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    role = Column(String, default="user")
    # created_at = Column(DateTime, default=datetime.utcnow)

    posts = relationship("Post", back_populates="owner")
    comments = relationship("Comment", back_populates="owner")

    # notifications = relationship("Notification", back_populates="user")
    shares = relationship("Share", back_populates="user", cascade="all, delete-orphan")
 




    