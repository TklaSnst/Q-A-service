from datetime import datetime
from typing import List
from pydantic import BaseModel, Field


class QuestionBase(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000, description="Question text")


class QuestionCreate(QuestionBase):
    pass


class QuestionResponse(QuestionBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class AnswerBase(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000, description="Answer text")
    user_id: str = Field(..., description="User identifier (UUID)")


class AnswerCreate(AnswerBase):
    pass


class AnswerResponse(AnswerBase):
    id: int
    question_id: int
    created_at: datetime

    class Config:
        from_attributes = True


class QuestionWithAnswersResponse(QuestionResponse):
    answers: List[AnswerResponse] = Field(default_factory=list)

    class Config:
        from_attributes = True
