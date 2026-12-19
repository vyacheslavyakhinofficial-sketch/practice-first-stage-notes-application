from fastapi import FastAPI
from contextlib import asynccontextmanager
from src.models.base import Base
from src.database.session import engine
from src.api.routers import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    with engine.connect() as conn:          
        Base.metadata.create_all(conn)
    yield
    engine.dispose()                      

app = FastAPI(lifespan=lifespan)

app.include_router(router)
