from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..schemas import UserCreate, LoginIn, TokenPair, TokenRefreshIn, UserOut
from ..models import User, RoleEnum
from ..auth import create_token, verify_password, hash_password
from ..deps import get_db

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/signup", response_model=UserOut, status_code=201)
async def signup(payload: UserCreate, db: AsyncSession = Depends(get_db)):
    exists = await db.execute(select(User).where(User.email == payload.email))
    if exists.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email already registered")
    user = User(email=payload.email, hashed_password=hash_password(payload.password))
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

@router.post("/login", response_model=TokenPair)
async def login(payload: LoginIn, db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(User).where(User.email == payload.email))
    user = res.scalar_one_or_none()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    access = create_token(user.email, minutes=30)
    refresh = create_token(user.email, minutes=60*24*30)
    return TokenPair(access_token=access, refresh_token=refresh)

@router.post("/refresh", response_model=TokenPair)
async def refresh(payload: TokenRefreshIn):
    # Validate refresh and mint new access+refresh
    from ..auth import decode_token
    data = decode_token(payload.refresh_token)
    email = data.get("sub")
    access = create_token(email, minutes=30)
    refresh = create_token(email, minutes=60*24*30)
    return TokenPair(access_token=access, refresh_token=refresh)
