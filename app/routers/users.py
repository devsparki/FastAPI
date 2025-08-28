from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..schemas import UserOut
from ..models import User, RoleEnum
from ..auth import require_roles, get_current_user
from ..deps import get_db

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/me", response_model=UserOut)
async def me(user: User = Depends(get_current_user)):
    return user

@router.get("/", response_model=list[UserOut])
async def list_users(db: AsyncSession = Depends(get_db), _: User = Depends(require_roles(RoleEnum.admin, RoleEnum.manager))):
    res = await db.execute(select(User))
    return list(res.scalars().all())
