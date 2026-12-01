from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI, APIRouter, HTTPException
from app.api.v1.api import api_router
from app.core.migrations import upgrade_database
from fastapi.middleware.cors import CORSMiddleware
from starlette.concurrency import run_in_threadpool


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    await run_in_threadpool(upgrade_database)
    yield


app = FastAPI(lifespan=lifespan)


app.include_router(api_router, prefix="/api")

@app.get("/")
async def root():
    return {"message": "Główna strona"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # kto może pytać
    allow_credentials=True,                   # czy wolno wysyłać ciasteczka
    allow_methods=["*"],                      # GET, POST, PUT, DELETE...
    allow_headers=["*"],                      # np. Authorization
)
@app.get("/health")
def health():
    return {"status": "ok"}



@app.api_route("/{path:path}", methods=["GET", "POST","PUT","PATCH","DELETE"], operation_id="custom_catch_all_route")
async def catch_all(path : str):
    raise HTTPException(status_code=404, detail=f"Route {path} not found")
