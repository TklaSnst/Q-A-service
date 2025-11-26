from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import questions, answers
from app.config import settings

app = FastAPI(
    title="Q&A Service API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(questions.router)
app.include_router(answers.router)


@app.get("/")
def root():
    return {
        "message": "Q&A Service API",
        "docs": "/docs",
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
