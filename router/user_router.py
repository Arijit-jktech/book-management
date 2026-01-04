from fastapi import APIRouter, Depends
from typing import List
from schemas import UserBase, UserDisplay
from sqlalchemy.ext.asyncio import AsyncSession
from db.database import get_db
from db import db_user
from auth.oauth2 import get_current_user

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

# Create user
@router.post("/", response_model=UserDisplay)
async def create_user(
    request: UserBase,
    db: AsyncSession = Depends(get_db)
):
    return await db_user.create_user(db, request)

# Listing all users
@router.get("/", response_model=List[UserDisplay])
async def get_all_users(db: AsyncSession = Depends(get_db), current_user: UserBase = Depends(get_current_user)):
    return await db_user.get_all_users(db)

# Getting user by ID
@router.get("/{id}", response_model=UserDisplay)
async def get_user(id: int, db: AsyncSession = Depends(get_db), current_user: UserBase = Depends(get_current_user)):
    return await db_user.get_user(db, id)

# Update User
@router.put("/update/{id}",response_model=UserDisplay)
async def update_user(
    id: int,
    request: UserBase,
    db: AsyncSession = Depends(get_db),
    current_user: UserBase = Depends(get_current_user)
):
    return await db_user.update_user(db, id, request)

# Delete User
@router.delete("/{id}")
async def delete_user(id: int, db: AsyncSession = Depends(get_db), current_user: UserBase = Depends(get_current_user)):
    return await db_user.delete_user(db, id)
