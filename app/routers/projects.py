from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from ..schemas import ProjectCreate, ProjectOut
from ..crud import projects as crud_projects
from ..auth import require_roles, get_current_user
from ..models import RoleEnum, User
from ..deps import get_db

router = APIRouter(prefix="/projects", tags=["projects"])

@router.post("/", response_model=ProjectOut, status_code=201)
async def create_project(payload: ProjectCreate, db: AsyncSession = Depends(get_db), _: User = Depends(require_roles(RoleEnum.manager, RoleEnum.admin))):
    return await crud_projects.create(db, name=payload.name, description=payload.description)

@router.get("/", response_model=list[ProjectOut])
async def list_projects(db: AsyncSession = Depends(get_db)):
    return await crud_projects.list_all(db)
