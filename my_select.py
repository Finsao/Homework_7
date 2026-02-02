from sqlalchemy import func, desc, and_
from sqlalchemy.orm import Session

from app.models import Student, Group, Teacher, Subject, Grade

# 1) Top 5 students by average grade
def select_1(session: Session):
    return (
        session.query(Student.fullname, func.round(func.avg(Grade.grade), 2).label("avg_grade"))
        .select_from(Grade)
        .join(Student)
        .group_by(Student.id)
        .order_by(desc("avg_grade"))
        .limit(5)
        .all()
    )

# 2) Best student by average grade for a subject (by subject_id)
def select_2(session: Session, subject_id: int):
    return (
        session.query(Student.fullname, func.round(func.avg(Grade.grade), 2).label("avg_grade"))
        .select_from(Grade)
        .join(Student)
        .filter(Grade.subject_id == subject_id)
        .group_by(Student.id)
        .order_by(desc("avg_grade"))
        .limit(1)
        .all()
    )

# 3) Average grade per group for a subject
def select_3(session: Session, subject_id: int):
    return (
        session.query(Group.name, func.round(func.avg(Grade.grade), 2).label("avg_grade"))
        .select_from(Grade)
        .join(Student)
        .join(Group)
        .filter(Grade.subject_id == subject_id)
        .group_by(Group.id)
        .order_by(desc("avg_grade"))
        .all()
    )

# 4) Average grade overall (stream)
def select_4(session: Session):
    return session.query(func.round(func.avg(Grade.grade), 2)).scalar()

# 5) Courses read by a teacher (by teacher_id)
def select_5(session: Session, teacher_id: int):
    return session.query(Subject.name).filter(Subject.teacher_id == teacher_id).all()

# 6) Students in a group (by group_id)
def select_6(session: Session, group_id: int):
    return session.query(Student.fullname).filter(Student.group_id == group_id).order_by(Student.fullname).all()

# 7) Grades of students in a group for a subject
def select_7(session: Session, group_id: int, subject_id: int):
    return (
        session.query(Student.fullname, Grade.grade, Grade.date_received)
        .select_from(Grade)
        .join(Student)
        .filter(and_(Student.group_id == group_id, Grade.subject_id == subject_id))
        .order_by(Student.fullname, Grade.date_received)
        .all()
    )

# 8) Average grade a teacher gives across their subjects
def select_8(session: Session, teacher_id: int):
    return (
        session.query(func.round(func.avg(Grade.grade), 2))
        .select_from(Grade)
        .join(Subject)
        .filter(Subject.teacher_id == teacher_id)
        .scalar()
    )

# 9) Courses attended by a student (distinct subjects) (by student_id)
def select_9(session: Session, student_id: int):
    return (
        session.query(Subject.name)
        .select_from(Grade)
        .join(Subject)
        .filter(Grade.student_id == student_id)
        .distinct()
        .order_by(Subject.name)
        .all()
    )

# 10) Courses a teacher teaches to a student (intersection) (by student_id, teacher_id)
def select_10(session: Session, student_id: int, teacher_id: int):
    return (
        session.query(Subject.name)
        .select_from(Grade)
        .join(Subject)
        .filter(and_(Grade.student_id == student_id, Subject.teacher_id == teacher_id))
        .distinct()
        .order_by(Subject.name)
        .all()
    )

# Extra (not required for 10): avg grade teacher gives to a specific student
def select_extra_1(session: Session, teacher_id: int, student_id: int):
    return (
        session.query(func.round(func.avg(Grade.grade), 2))
        .select_from(Grade)
        .join(Subject)
        .filter(and_(Subject.teacher_id == teacher_id, Grade.student_id == student_id))
        .scalar()
    )

# Extra (not required for 10): grades in a group for a subject on last lesson date
def select_extra_2(session: Session, group_id: int, subject_id: int):
    subq_last_date = (
        session.query(func.max(Grade.date_received))
        .select_from(Grade)
        .join(Student)
        .filter(and_(Student.group_id == group_id, Grade.subject_id == subject_id))
        .scalar_subquery()
    )
    return (
        session.query(Student.fullname, Grade.grade, Grade.date_received)
        .select_from(Grade)
        .join(Student)
        .filter(and_(Student.group_id == group_id, Grade.subject_id == subject_id, Grade.date_received == subq_last_date))
        .order_by(Student.fullname)
        .all()
    )
