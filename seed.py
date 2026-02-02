import random
from datetime import date, timedelta

from faker import Faker
from sqlalchemy import text

from app.session import get_session
from app.models import Group, Student, Teacher, Subject, Grade

fake = Faker()

GROUPS = ["AD-101", "AD-102", "AD-103"]
SUBJECTS = ["Math", "Physics", "History", "Literature", "Chemistry", "Biology", "IT", "English"]

def reset_db(session):
    # For re-seeding: truncate in safe order
    # Works for Postgres and SQLite
    session.execute(text("DELETE FROM grades"))
    session.execute(text("DELETE FROM subjects"))
    session.execute(text("DELETE FROM students"))
    session.execute(text("DELETE FROM teachers"))
    session.execute(text("DELETE FROM groups"))

def main():
    with get_session() as session:
        reset_db(session)

        # Create groups
        groups = [Group(name=name) for name in GROUPS]
        session.add_all(groups)
        session.flush()

        # Create teachers
        teachers_count = random.randint(3, 5)
        teachers = [Teacher(fullname=fake.name()) for _ in range(teachers_count)]
        session.add_all(teachers)
        session.flush()

        # Create subjects (5-8) with teacher
        subjects_count = random.randint(5, 8)
        chosen_subjects = random.sample(SUBJECTS, k=subjects_count)
        subjects = []
        for s in chosen_subjects:
            subjects.append(Subject(name=s, teacher=random.choice(teachers)))
        session.add_all(subjects)
        session.flush()

        # Create students (30-50)
        students_count = random.randint(30, 50)
        students = []
        for _ in range(students_count):
            students.append(Student(fullname=fake.name(), group=random.choice(groups)))
        session.add_all(students)
        session.flush()

        # Create grades: up to 20 per student across subjects
        start = date.today() - timedelta(days=120)
        for st in students:
            grades_n = random.randint(10, 20)
            for _ in range(grades_n):
                subj = random.choice(subjects)
                g = Grade(
                    student=st,
                    subject=subj,
                    grade=random.randint(1, 12),
                    date_received=start + timedelta(days=random.randint(0, 120)),
                )
                session.add(g)

        print("✅ Seed completed.")
        print(f"Groups: {len(groups)}, Teachers: {len(teachers)}, Subjects: {len(subjects)}, Students: {len(students)}")

if __name__ == "__main__":
    main()
