from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..schemas import IssueCreate, IssueUpdate, IssueOut
from ..crud import issues as crud_issues
from ..auth import get_current_user
from ..models import Issue, User
from ..deps import get_db
from ..services import cache
import json

router = APIRouter(prefix="/issues", tags=["issues"])

@router.post("/", response_model=IssueOut, status_code=201)
async def create_issue(payload: IssueCreate, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    issue = await crud_issues.create(db, title=payload.title, description=payload.description, project_id=payload.project_id, reporter_id=user.id, assignee_id=payload.assignee_id)
    # naive cache bust
    cache.set(f"issues:project:{payload.project_id}", None, ex=1)
    return issue

@router.get("/by-project/{project_id}", response_model=list[IssueOut])
async def list_by_project(project_id: int, db: AsyncSession = Depends(get_db)):
    key = f"issues:project:{project_id}"
    cached = cache.get(key)
    if cached:
        return [IssueOut(**obj) for obj in json.loads(cached)]
    items = await crud_issues.list_by_project(db, project_id=project_id)
    data = [IssueOut.model_validate(i).model_dump() for i in items]
    try:
        import redis  # ensure JSON is string
        cache.set(key, json.dumps(data), ex=30)
    except Exception:
        pass
    return items

@router.get("/{issue_id}", response_model=IssueOut)
async def get_issue(issue_id: int, db: AsyncSession = Depends(get_db)):
    issue = await crud_issues.get(db, issue_id=issue_id)
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    return issue

@router.patch("/{issue_id}", response_model=IssueOut)
async def update_issue(issue_id: int, payload: IssueUpdate, db: AsyncSession = Depends(get_db)):
    issue = await crud_issues.get(db, issue_id=issue_id)
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    updated = await crud_issues.update(db, issue, **payload.model_dump(exclude_unset=True))
    return updated

@router.delete("/{issue_id}", status_code=204)
async def delete_issue(issue_id: int, db: AsyncSession = Depends(get_db)):
    issue = await crud_issues.get(db, issue_id=issue_id)
    if not issue:
        return
    await crud_issues.delete(db, issue)
