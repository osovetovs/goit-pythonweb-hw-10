from fastapi import APIRouter, Depends, Query, status, HTTPException
from sqlalchemy.orm import Session

from conf.db import get_db
from models import User
from repository import contacts as repository_contacts
from schemas import ContactCreate, ContactResponse, ContactUpdate
from services.auth import get_current_user

router = APIRouter(prefix="/contacts", tags=["contacts"])


@router.post("/", response_model=ContactResponse, status_code=status.HTTP_201_CREATED)
def create_contact(
    contact: ContactCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return repository_contacts.create_contact(db, contact, current_user)


@router.get("/", response_model=list[ContactResponse])
def get_contacts(
    skip: int = 0,
    limit: int = Query(default=100, le=500),
    first_name: str | None = None,
    last_name: str | None = None,
    email: str | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return repository_contacts.get_contacts(
        db=db,
        user=current_user,
        skip=skip,
        limit=limit,
        first_name=first_name,
        last_name=last_name,
        email=email,
    )


@router.get("/birthdays", response_model=list[ContactResponse])
def get_upcoming_birthdays(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return repository_contacts.get_upcoming_birthdays(db, current_user)


@router.get("/{contact_id}", response_model=ContactResponse)
def get_contact(
    contact_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    contact = repository_contacts.get_contact(db, contact_id, current_user)

    if contact is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contact not found",
        )

    return contact


@router.put("/{contact_id}", response_model=ContactResponse)
def update_contact(
    contact_id: int,
    contact: ContactUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    updated_contact = repository_contacts.update_contact(
        db,
        contact_id,
        contact,
        current_user,
    )

    if updated_contact is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contact not found",
        )

    return updated_contact


@router.delete("/{contact_id}", response_model=ContactResponse)
def delete_contact(
    contact_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    contact = repository_contacts.delete_contact(db, contact_id, current_user)

    if contact is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contact not found",
        )

    return contact