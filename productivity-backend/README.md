# Productivity API

A secure Flask backend API for a productivity application with JWT authentication, user‑owned notes, pagination, and full CRUD operations.

## Features

- User signup, login, and profile management
- JWT‑based authentication (tokens stored in localStorage)
- Full CRUD operations for notes (title, content, category, mood, archived status)
- Pagination and filtering on the notes index route
- User isolation (users can only access their own notes)
- SQLite database with Flask‑SQLAlchemy
- Marshmallow schemas for request validation and serialization
- Seed file with fake data for testing

## Tech Stack

- Python 3.8+
- Flask 2.2.2
- Flask‑SQLAlchemy 3.0.3
- Flask‑JWT‑Extended 4.4.4
- Flask‑BCrypt 1.0.1
- Marshmallow 3.20.1
- Faker 15.3.2
- SQLite (development)

## Installation

### 1. Clone the repository
git clone <https://github.com/solomonkirumba/flask-jwt-base-template.git>
cd productivity-backend

### 2. Install dependencies
pipenv install
pipenv shell

### 3. Set up the database
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

### 4. Seed the database
python -m app.seed

### 5. Run the application
python run.py
The API will be available at http://localhost:5555

## Environment Variables
Create a .env file in the root directory:
JWT_SECRET_KEY=your-secret-key
DATABASE_URL=sqlite:///app.db

## API Endpoints
### Authentication

POST---	/signup	(Create a new user)
POST---	/login	(Login and receive JWT token)
GET---/me (Get current user profile)
POST---/logout (client discards token)	

### Notes (User‑Owned Resource)
GET	---/notes/?page=1&per_page=10	
GET	---/notes/<id>	
POST ---/notes/	Create a new note
PUT/PATCH ---/notes/<id>
DELETE ---/notes/<id>