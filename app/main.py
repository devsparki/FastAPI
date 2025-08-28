from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from .config import settings
from .db import engine, Base
from .routers import auth as auth_router
from .routers import users as users_router
from .routers import projects as projects_router
from .routers import issues as issues_router

app = FastAPI(title=settings.APP_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router.router, prefix=settings.API_PREFIX)
app.include_router(users_router.router, prefix=settings.API_PREFIX)
app.include_router(projects_router.router, prefix=settings.API_PREFIX)
app.include_router(issues_router.router, prefix=settings.API_PREFIX)

@app.on_event("startup")
async def on_startup():
    # Auto-create tables if not present (dev only)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/health")
async def health():
    return {"status": "ok"}
