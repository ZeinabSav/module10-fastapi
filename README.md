Module 14 FastAPI Calculator
Run Application
uvicorn main:app --reload
Run Tests
pytest
API Documentation
http://127.0.0.1:8000/docs

Endpoints
Users
POST /users

POST /users/login

Calculations
GET /calculations

GET /calculations/{calculation_id}

POST /calculations

PUT /calculations/{calculation_id}

DELETE /calculations/{calculation_id}

Technologies
FastAPI
SQLAlchemy
SQLite
Pydantic
Pytest
Python-JOSE
GitHub Actions
Reflection
For this assignment, I implemented BREAD functionality for calculations using FastAPI. I created endpoints for browsing, reading, adding, updating, and deleting calculations. I used SQLAlchemy for database operations and Pydantic for validation. The project also included automated testing and GitHub Actions integration for continuous integration. The biggest challenges were resolving Git merge conflicts and fixing GitHub Actions workflow errors. This project improved my understanding of REST APIs, testing, and CI/CD practices.

Repository
https://github.com/ZeinabSav/module10-fastapi

New Feature
Added two new calculator operations:

Power
Example:

2 ^ 3 = 8

Modulus
Example:

10 % 3 = 1

Running the Application
uvicorn main:app --reload
Docker Hub Repository
Docker Hub deployment not configured for this project.