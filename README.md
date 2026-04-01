# Finance Tracker Backend API

A ready-made Python backend project built using **FastAPI**, **SQLite**, and **JWT Authentication**.

## Features
- User Registration & Login
- Role Based Access (Admin, Analyst, Viewer)
- CRUD for Transactions
- Filters (date, category, type)
- Summary Analytics
- CSV Export
- Swagger Docs

## Run Project

### 1. Install dependencies
pip install -r requirements.txt

### 2. Run server
uvicorn app.main:app --reload

### 3. Open Swagger Docs
http://127.0.0.1:8000/docs

## Seed Demo Users
python -m app.seed

Demo users:
- admin@finance.com / admin123
- analyst@finance.com / analyst123
- viewer@finance.com / viewer123
