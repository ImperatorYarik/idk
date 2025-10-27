# Simple FastAPI Template

A simple FastAPI application with a POST endpoint for user management.

## Features

- FastAPI with automatic OpenAPI documentation
- POST endpoint to create users
- GET endpoints to retrieve users
- DELETE endpoint to remove users
- Input validation with Pydantic models
- CORS middleware enabled

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the development server:
```bash
python run_server.py
```

Or run directly with uvicorn:
```bash
cd app
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints

The API will be available at `http://localhost:8000`

### Endpoints:

- `GET /` - Root endpoint
- `GET /health` - Health check
- `POST /api/v1/users` - Create a new user
- `GET /api/v1/users` - Get all users
- `GET /api/v1/users/{user_id}` - Get a specific user
- `DELETE /api/v1/users/{user_id}` - Delete a user

### API Documentation

Once the server is running, you can access:
- Interactive API docs: `http://localhost:8000/docs`
- Alternative API docs: `http://localhost:8000/redoc`

## Example Usage

### Create a user (POST):
```bash
curl -X POST "http://localhost:8000/api/v1/users" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "John Doe",
       "email": "john@example.com",
       "age": 30
     }'
```

### Get all users (GET):
```bash
curl "http://localhost:8000/api/v1/users"
```

### Get a specific user (GET):
```bash
curl "http://localhost:8000/api/v1/users/1"
```

### Delete a user (DELETE):
```bash
curl -X DELETE "http://localhost:8000/api/v1/users/1"
```

## Project Structure

```
├── app/
│   ├── main.py              # FastAPI application entry point
│   └── src/
│       └── api/
│           ├── __init__.py
│           ├── models.py    # Pydantic models
│           └── routes.py    # API routes
├── requirements.txt         # Python dependencies
├── run_server.py           # Development server runner
└── README.md               # This file
```
