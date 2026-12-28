from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True)
    user_email = Column(String, nullable=False)
    subject_id = Column(Integer, nullable=True)


class Subject(Base):
    __tablename__ = "subject"

    subject_id = Column(Integer, primary_key=True)
    subject_title = Column(String, nullable=False)


class Student(Base):
    __tablename__ = "student"

    user_id = Column(Integer, primary_key=True)
    level = Column(String, nullable=True)
    education_form = Column(String, nullable=True)
    subject_id = Column(Integer, nullable=True)


class GroupStudent(Base):
    __tablename__ = "group_student"

    user_id = Column(Integer, primary_key=True)
    group_id = Column(Integer, nullable=True)
