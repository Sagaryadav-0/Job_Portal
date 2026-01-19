from fastapi import APIRouter, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from .database import AsyncSessionLocal
from .models import User
from .schemas import UserCreate, UserLogin
from app.auth.utils import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/signup")
async def signup(user: UserCreate):
    async with AsyncSessionLocal() as session:
        result = await session.execute(
            select(User).where(User.email == user.email)
        )
        existing_user = result.scalar_one_or_none()

        if existing_user:
            raise HTTPException(status_code=400, detail="Email already registered")

        new_user = User(
            email=user.email,
            hashed_password=hash_password(user.password),
            role=user.role
        )

        session.add(new_user)
        await session.commit()

        return {"message": "User registered successfully"}

@router.post("/login")
async def login(user: UserLogin):
    async with AsyncSessionLocal() as session:
        result = await session.execute(
            select(User).where(User.email == user.email)
        )
        db_user = result.scalar_one_or_none()

        if not db_user:
            raise HTTPException(status_code=400, detail="Invalid credentials")

        if not verify_password(user.password, db_user.hashed_password):
            raise HTTPException(status_code=400, detail="Invalid credentials")

        token = create_access_token({
            "sub": db_user.email,
            "role": db_user.role
        })

        return {"access_token": token, "token_type": "bearer"}