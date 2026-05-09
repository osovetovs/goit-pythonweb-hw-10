import cloudinary
import cloudinary.uploader
from fastapi import UploadFile

from conf.config import settings

cloudinary.config(
    cloud_name=settings.cloudinary_name,
    api_key=settings.cloudinary_api_key,
    api_secret=settings.cloudinary_api_secret,
    secure=True,
)


def upload_avatar(file: UploadFile, user_id: int) -> str:
    result = cloudinary.uploader.upload(
        file.file,
        folder="goit_hw10_avatars",
        public_id=f"user_{user_id}",
        overwrite=True,
    )

    return result["secure_url"]