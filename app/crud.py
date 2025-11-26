from typing import List, Optional
from sqlalchemy.orm import Session

from app.models import Question, Answer
from app.schemas import QuestionCreate, AnswerCreate

class QuestionNotFoundError(Exception):
    pass


class AnswerNotFoundError(Exception):
    pass


def get_questions(db: Session, skip: int = 0, limit: int = 100) -> List[Question]:
    return db.query(Question).offset(skip).limit(limit).all()


def get_question(db: Session, question_id: int) -> Optional[Question]:
    return db.query(Question).filter(Question.id == question_id).first()


def get_question_with_answers(db: Session, question_id: int) -> Optional[Question]:
    question = db.query(Question).filter(Question.id == question_id).first()
    return question


def create_question(db: Session, question: QuestionCreate) -> Question:
    db_question = Question(text=question.text)
    db.add(db_question)
    db.commit()
    db.refresh(db_question)
    return db_question


def delete_question(db: Session, question_id: int) -> bool:
    question = get_question(db, question_id)
    if not question:
        return False
    db.delete(question)
    db.commit()
    return True


def get_answer(db: Session, answer_id: int) -> Optional[Answer]:
    return db.query(Answer).filter(Answer.id == answer_id).first()


def get_answers_by_question(db: Session, question_id: int) -> List[Answer]:
    return db.query(Answer).filter(Answer.question_id == question_id).all()


def create_answer(db: Session, question_id: int, answer: AnswerCreate) -> Answer:
    question = get_question(db, question_id)
    if not question:
        raise QuestionNotFoundError(f"Question with id {question_id} not found")

    db_answer = Answer(
        question_id=question_id,
        user_id=answer.user_id,
        text=answer.text,
    )
    db.add(db_answer)
    db.commit()
    db.refresh(db_answer)
    return db_answer


def delete_answer(db: Session, answer_id: int) -> bool:
    answer = get_answer(db, answer_id)
    if not answer:
        return False
    db.delete(answer)
    db.commit()
    return True
