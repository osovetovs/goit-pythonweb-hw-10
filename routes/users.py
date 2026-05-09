from fastapi import APIRouter, Depends, File, Request, UploadFile
from sqlalchemy.orm import Session

from conf.db import get_db
from models import User
from repository import users as repository_users
from schemas import UserResponse
from services.auth import get_current_user
from services.cloudinary_service import upload_avatar
from services.limiter import limiter

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserResponse)
@limiter.limit("5/minute")
def get_me(
    request: Request,
    current_user: User = Depends(get_current_user),
):
    return current_user


@router.patch("/avatar", response_model=UserResponse)
def update_avatar(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    avatar_url = upload_avatar(file, current_user.id)
    return repository_users.update_avatar(db, current_user, avatar_url)