# API Integration Interview Practice

This is a multi-part interview simulation focusing on API integration skills.

## Setup
1. Create virtual environment: `python3 -m venv venv`
2. Activate virtual environment: `source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Start the mock API server: `python mock_server.py`
5. The server will run on `http://localhost:8000`
6. View API docs at: `http://localhost:8000/docs`
7. Complete the challenges in `interview_challenges.py`

## API Documentation
The mock server provides the following endpoints:

### Users API
- `GET /users` - Get all users
- `GET /users/{id}` - Get user by ID
- `POST /users` - Create new user
- `PUT /users/{id}` - Update user
- `DELETE /users/{id}` - Delete user

### Orders API  
- `GET /orders` - Get all orders
- `GET /orders/{id}` - Get order by ID
- `POST /orders` - Create new order
- `PUT /orders/{id}/status` - Update order status

### Analytics API
- `GET /analytics/user-stats` - Get user statistics
- `POST /analytics/report` - Generate custom report

## Data Models

### User
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "created_at": "2024-01-01T00:00:00Z"
}
```

### Order
```json
{
  "id": 1,
  "user_id": 1,
  "product": "Widget",
  "quantity": 2,
  "price": 29.99,
  "status": "pending",
  "created_at": "2024-01-01T00:00:00Z"
}
```

## Time Limit: 60 minutes total
- Part 1: 15 minutes
- Part 2: 15 minutes  
- Part 3: 15 minutes
- Part 4: 15 minutes
