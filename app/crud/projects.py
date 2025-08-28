from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..models import Project

async def create(session: AsyncSession, name: str, description: str | None = None) -> Project:
    project = Project(name=name, description=description)
    session.add(project)
    await session.commit()
    await session.refresh(project)
    return project

async def list_all(session: AsyncSession) -> list[Project]:
    res = await session.execute(select(Project).order_by(Project.created_at.desc()))
    return list(res.scalars().all())
