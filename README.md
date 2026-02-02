# Homework #7 — SQLAlchemy + Alembic + Seed + Selects (+ optional CLI CRUD)

## 0) Setup DB (Postgres via Docker)
```bash
docker run --name some-postgres -p 5432:5432 -e POSTGRES_PASSWORD=mysecretpassword -d postgres
```
Create `.env` from `.env.example` and set `DATABASE_URL`.

## 1) Install
```bash
python -m venv .venv
# windows: .venv\Scripts\activate
# linux/mac: source .venv/bin/activate
pip install -r requirements.txt
```

## 2) Alembic migrations
```bash
alembic upgrade head
```

## 3) Seed DB with random data
```bash
python seed.py
```

## 4) Run selects (10 queries)
```bash
python run_selects.py
```

## Optional: CLI CRUD (extra task)
Examples:
```bash
python main.py -a create -m Teacher -n "Boris Jonson"
python main.py -a list   -m Teacher
python main.py -a update -m Teacher --id 3 -n "Andry Bezos"
python main.py -a remove -m Teacher --id 3
```

Models: Group, Student, Teacher, Subject, Grade
