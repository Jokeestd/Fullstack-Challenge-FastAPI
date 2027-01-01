from fastapi import FastAPI
from .api.v1.router import api_router
from contextlib import asynccontextmanager
from .core.database import init_db
from .models.notification import Notification

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    init_db()
    yield
    # Shutdown logic

app = FastAPI(lifespan=lifespan)
app.include_router(api_router, prefix="/api/v1")

@app.get("/home")
def home():
  return {"message": "Welcome to the home page"}