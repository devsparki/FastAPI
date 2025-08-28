import asyncio
import os
import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from app.db import Base
from app.main import app
from app.config import settings

@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()

@pytest.fixture(autouse=True, scope="session")
def use_test_db(tmp_path_factory):
    db_path = tmp_path_factory.mktemp("data") / "test.db"
    settings.DATABASE_URL = f"sqlite+aiosqlite:///{db_path}"
    yield

@pytest.fixture
async def client():
    async with AsyncClient(app=app, base_url="http://test") as c:
        yield c
