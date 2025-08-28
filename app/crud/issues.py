from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..models import Issue, IssueStatus

async def create(session: AsyncSession, title: str, description: str | None, project_id: int, reporter_id: int, assignee_id: int | None):
    issue = Issue(title=title, description=description, project_id=project_id, reporter_id=reporter_id, assignee_id=assignee_id)
    session.add(issue)
    await session.commit()
    await session.refresh(issue)
    return issue

async def list_by_project(session: AsyncSession, project_id: int) -> list[Issue]:
    res = await session.execute(select(Issue).where(Issue.project_id == project_id).order_by(Issue.created_at.desc()))
    return list(res.scalars().all())

async def get(session: AsyncSession, issue_id: int) -> Issue | None:
    res = await session.execute(select(Issue).where(Issue.id == issue_id))
    return res.scalar_one_or_none()

async def update(session: AsyncSession, issue: Issue, **fields) -> Issue:
    for k, v in fields.items():
        if v is not None:
            setattr(issue, k, v)
    await session.commit()
    await session.refresh(issue)
    return issue

async def delete(session: AsyncSession, issue: Issue) -> None:
    await session.delete(issue)
    await session.commit()
