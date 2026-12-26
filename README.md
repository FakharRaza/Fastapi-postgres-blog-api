# FastAPI Blog API

A RESTful Blog API built with **FastAPI**, **PostgreSQL**, **SQLAlchemy**, and **JWT Authentication**. It supports full CRUD operations, secure user login, pagination, and search functionality.

## Features

- **CRUD Operations:** Create, read, update, and delete blog posts.
- **JWT Authentication:** Secure login and protected routes using `python-jose` and `passlib[bcrypt]`.
- **PostgreSQL Integration:** Database modeling and session management with SQLAlchemy.
- **Pagination & Search:** Filter blogs by title (case-insensitive) and paginate results using `page` and `limit` query parameters.
- **Environment Configuration:** Secure secret management using `python-dotenv`.

## Tech Stack

- **Backend:** FastAPI, Uvicorn
- **Database:** PostgreSQL, SQLAlchemy
- **Auth & Security:** JWT (`python-jose`), Bcrypt (`passlib`), `python-multipart`
- **Validation:** Pydantic

## Project Structure

```text
├── main.py          # API routes and application entry point
├── auth.py          # JWT creation, verification, and password hashing
├── database.py      # PostgreSQL connection and session setup
├── models.py        # SQLAlchemy database models
├── schemas.py       # Pydantic request/response schemas
├── .env             # Environment variables (not committed)
└── .gitignore
