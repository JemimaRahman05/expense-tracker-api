# Expense Tracker API

A REST API for recording personal income and expenses. Each user signs in with a JWT and can only see their own transactions.

**Built with:** FastAPI, SQLAlchemy, PostgreSQL, Pydantic, Pytest

## Features

- Registration and login with bcrypt-hashed passwords and 30-minute JWT access tokens
- Create, read, update and delete transactions
- Filter by type, category and amount range
- Request validation with Pydantic
- Tests that run on an in-memory SQLite database

## Endpoints

| Method | Path | Description |
|---|---|---|
| POST | `/auth/register` | Create an account |
| POST | `/auth/login` | Get an access token |
| GET | `/transactions` | List your transactions |
| POST | `/transactions` | Add a transaction |
| GET | `/transactions/filter` | Filter by `type`, `category`, `minimum_amount`, `maximum_amount` |
| GET | `/transactions/{transaction_id}` | Get one transaction |
| PUT | `/transactions/{transaction_id}` | Update a transaction |
| DELETE | `/transactions/{transaction_id}` | Delete a transaction |

All `/transactions` endpoints need an `Authorization: Bearer <token>` header.

## Run locally

```bash
git clone https://github.com/JemimaRahman05/expense-tracker-api.git
cd expense-tracker-api
python -m venv venv
venv\Scripts\activate        # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env`, fill in `DATABASE_URL` and `SECRET_KEY`, then start the server:

```bash
uvicorn main:app --reload
```

Interactive docs are at http://127.0.0.1:8000/docs.

## Run the tests

```bash
python -m pytest
```
