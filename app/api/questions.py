from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud, schemas

router = APIRouter(prefix="/questions", tags=["questions"])


@router.get("/", response_model=List[schemas.QuestionResponse])
def get_questions(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    return crud.get_questions(db, skip=skip, limit=limit)


@router.post("/", response_model=schemas.QuestionResponse, status_code=status.HTTP_201_CREATED)
def create_question(
    question: schemas.QuestionCreate,
    db: Session = Depends(get_db),
):
    return crud.create_question(db, question)


@router.get("/{question_id}", response_model=schemas.QuestionWithAnswersResponse)
def get_question(
    question_id: int,
    db: Session = Depends(get_db),
):
    question = crud.get_question_with_answers(db, question_id)
    if not question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found",
        )
    return question


@router.delete("/{question_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_question(
    question_id: int,
    db: Session = Depends(get_db),
):
    deleted = crud.delete_question(db, question_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found",
        )
    return None


@router.post("/{question_id}/answers/", response_model=schemas.AnswerResponse, status_code=status.HTTP_201_CREATED)
def create_answer(
    question_id: int,
    answer: schemas.AnswerCreate,
    db: Session = Depends(get_db),
):
    try:
        db_answer = crud.create_answer(db, question_id, answer)
        return db_answer
    except crud.QuestionNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found",
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create answer",
        )

