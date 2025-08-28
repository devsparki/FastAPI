from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..models import User, RoleEnum
from ..auth import hash_password

async def get_by_email(session: AsyncSession, email: str):
    res = await session.execute(select(User).where(User.email == email))
    return res.scalar_one_or_none()

async def create(session: AsyncSession, email: str, password: str, role: RoleEnum = RoleEnum.reporter) -> User:
    user = User(email=email, hashed_password=hash_password(password), role=role)
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return user
