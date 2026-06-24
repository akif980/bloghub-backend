# app/models.py
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from db.database import Base

class Share(Base):
    __tablename__ = "shares"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    post_id = Column(Integer, ForeignKey("posts.id"))
    shared_at = Column(DateTime, default=datetime.utcnow)
    share_link = Column(String, nullable=False)

    post = relationship("Post", back_populates="shares")
    user = relationship("User", back_populates="shares")