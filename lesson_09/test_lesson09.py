import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from db_config import DB_URL
from models import Student, Subject, User


@pytest.fixture(scope="module")
def engine():
    eng = create_engine(DB_URL)
    yield eng
    eng.dispose()


@pytest.fixture(scope="module")
def session_factory(engine):
    return sessionmaker(bind=engine)


@pytest.fixture
def session(session_factory):
    s = session_factory()
    yield s
    s.close()


def test_add_user(session):
    """Тест добавления пользователя (users)."""
    user = User(
        user_id=990001,
        user_email="test_user_990001@example.com",
        subject_id=1,
    )
    session.add(user)
    session.commit()

    fetched = session.query(User).filter_by(user_id=990001).first()
    assert fetched is not None
    assert fetched.user_email == "test_user_990001@example.com"

    # уборка за собой
    session.delete(fetched)
    session.commit()


def test_update_subject(session):
    """Тест изменения предмета (subject)."""
    subject = Subject(subject_id=990002, subject_title="Test Subject Original")
    session.add(subject)
    session.commit()

    subject_to_update = (
        session.query(Subject).filter_by(subject_id=990002).first()
    )
    assert subject_to_update is not None

    subject_to_update.subject_title = "Test Subject Updated"
    session.commit()

    session.expire_all()
    updated = session.query(Subject).filter_by(subject_id=990002).first()
    assert updated is not None
    assert updated.subject_title == "Test Subject Updated"

    # уборка
    session.delete(updated)
    session.commit()


def test_delete_student(session):
    """Тест удаления студента (student)."""
    student = Student(
        user_id=990003,
        level="Beginner",
        education_form="personal",
        subject_id=1,
    )
    session.add(student)
    session.commit()

    student_to_delete = (
        session.query(Student).filter_by(user_id=990003).first()
    )
    assert student_to_delete is not None

    session.delete(student_to_delete)
    session.commit()

    deleted = session.query(Student).filter_by(user_id=990003).first()
    assert deleted is None
