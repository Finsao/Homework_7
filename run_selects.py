from app.session import get_session
import my_select as qs
from app.models import Subject, Teacher, Group, Student

def main():
    with get_session() as session:
        print("1) Top 5 students by avg:", qs.select_1(session))

        subject = session.query(Subject).first()
        teacher = session.query(Teacher).first()
        group = session.query(Group).first()
        student = session.query(Student).first()

        if subject:
            print("2) Best student for subject:", subject.name, qs.select_2(session, subject.id))
            print("3) Avg per group for subject:", subject.name, qs.select_3(session, subject.id))
        print("4) Avg overall:", qs.select_4(session))

        if teacher:
            print("5) Courses by teacher:", teacher.fullname, qs.select_5(session, teacher.id))
            print("8) Avg grade by teacher:", teacher.fullname, qs.select_8(session, teacher.id))

        if group:
            print("6) Students in group:", group.name, qs.select_6(session, group.id))
            if subject:
                print("7) Grades in group for subject:", qs.select_7(session, group.id, subject.id))

        if student:
            print("9) Courses attended by student:", student.fullname, qs.select_9(session, student.id))
            if teacher:
                print("10) Courses student has with teacher:", qs.select_10(session, student.id, teacher.id))

if __name__ == "__main__":
    main()
