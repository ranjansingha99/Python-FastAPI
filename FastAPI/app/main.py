from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.routers import todos, ai
from app.auth import router as auth_router
from app.database import create_db_and_tables

@asynccontextmanager
async def lifespan(app: FastAPI):
    # What happens on startup
    create_db_and_tables()
    yield
    # What happens on shutdown

app = FastAPI(
    title="Todo & AI API",
    description="A structured FastAPI application with AI integrations",
    version="1.0.0",
    lifespan=lifespan
)

# Phase 5: Add CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with specific React/Next.js domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the routers
app.include_router(todos.router)
app.include_router(ai.router)
app.include_router(auth_router)

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Welcome to the structured FastAPI Todo & AI App!"}
