import argparse
from datetime import date

from app.session import get_session
from app.models import Group, Student, Teacher, Subject, Grade

MODELS = {
    "Group": Group,
    "Student": Student,
    "Teacher": Teacher,
    "Subject": Subject,
    "Grade": Grade,
}

def parse_args():
    p = argparse.ArgumentParser(description="Homework #7 CLI CRUD")
    p.add_argument("-a", "--action", required=True, choices=["create", "list", "update", "remove"])
    p.add_argument("-m", "--model", required=True, choices=list(MODELS.keys()))
    p.add_argument("--id", type=int)
    p.add_argument("-n", "--name", dest="name")
    p.add_argument("--group_id", type=int)
    p.add_argument("--teacher_id", type=int)
    p.add_argument("--student_id", type=int)
    p.add_argument("--subject_id", type=int)
    p.add_argument("--grade", type=int)
    p.add_argument("--date_received", type=str, help="YYYY-MM-DD")
    return p.parse_args()

def create(session, model_name, args):
    Model = MODELS[model_name]

    if model_name == "Group":
        obj = Group(name=args.name)
    elif model_name == "Teacher":
        obj = Teacher(fullname=args.name)
    elif model_name == "Student":
        if not args.group_id:
            raise SystemExit("Student requires --group_id")
        obj = Student(fullname=args.name, group_id=args.group_id)
    elif model_name == "Subject":
        obj = Subject(name=args.name, teacher_id=args.teacher_id)
    elif model_name == "Grade":
        if not (args.student_id and args.subject_id and args.grade and args.date_received):
            raise SystemExit("Grade requires --student_id --subject_id --grade --date_received")
        d = date.fromisoformat(args.date_received)
        obj = Grade(student_id=args.student_id, subject_id=args.subject_id, grade=args.grade, date_received=d)
    else:
        raise SystemExit("Unknown model")

    session.add(obj)
    session.flush()
    print("Created:", obj)

def list_all(session, model_name):
    Model = MODELS[model_name]
    rows = session.query(Model).all()
    for r in rows:
        print(r)
    if not rows:
        print("No rows.")

def update(session, model_name, args):
    if not args.id:
        raise SystemExit("update requires --id")
    Model = MODELS[model_name]
    obj = session.query(Model).filter(Model.id == args.id).first()
    if not obj:
        print("Not found")
        return

    if model_name == "Group":
        if args.name: obj.name = args.name
    elif model_name == "Teacher":
        if args.name: obj.fullname = args.name
    elif model_name == "Student":
        if args.name: obj.fullname = args.name
        if args.group_id: obj.group_id = args.group_id
    elif model_name == "Subject":
        if args.name: obj.name = args.name
        if args.teacher_id is not None: obj.teacher_id = args.teacher_id
    elif model_name == "Grade":
        if args.grade is not None: obj.grade = args.grade
        if args.date_received: obj.date_received = date.fromisoformat(args.date_received)
        if args.student_id: obj.student_id = args.student_id
        if args.subject_id: obj.subject_id = args.subject_id

    print("Updated:", obj)

def remove(session, model_name, args):
    if not args.id:
        raise SystemExit("remove requires --id")
    Model = MODELS[model_name]
    obj = session.query(Model).filter(Model.id == args.id).first()
    if not obj:
        print("Not found")
        return
    session.delete(obj)
    print("Removed.")

def main():
    args = parse_args()
    with get_session() as session:
        if args.action == "create":
            create(session, args.model, args)
        elif args.action == "list":
            list_all(session, args.model)
        elif args.action == "update":
            update(session, args.model, args)
        elif args.action == "remove":
            remove(session, args.model, args)

if __name__ == "__main__":
    main()
