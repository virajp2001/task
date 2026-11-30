from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI

from app import models  # noqa: F401
from app.database import Base, engine
from app.routers.tasks import router as tasks_router


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Task Manager API", description="REST API for managing tasks", version="1.0.0", lifespan=lifespan)
app.include_router(tasks_router)


@app.get("/health", tags=["health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}
