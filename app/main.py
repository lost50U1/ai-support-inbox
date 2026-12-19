from fastapi import FastAPI

from app.routers import conversations

app = FastAPI()

app.include_router(conversations.router)


@app.get("/")
def root():
    return {"message": "Hello world!"}


@app.get("/health")
def health():
    return {"status": "ok"}
