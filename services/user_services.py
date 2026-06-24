from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import get_db
from core.auth import get_current_user
from schemas.posts import UserUpdate, UserOut
from models import User
from core.security import hash_password

router = APIRouter()


@router.put("/profile", response_model=UserOut)
def update_userprofile(
    data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # check email already exists
    if data.email:
        existing = db.query(User).filter(User.email == data.email).first()
        if existing and existing.id != current_user.id:
            raise HTTPException(status_code=400, detail="Email already exists")

    # update fields
    if data.username:
        current_user.username = data.username

    if data.email:
        current_user.email = data.email

    if data.password:
        current_user.password = hash_password(data.password)

    db.commit()
    db.refresh(current_user)

    return current_user