from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uvicorn

app = FastAPI(title="Mock API Server", version="1.0.0")

# Data models
class User(BaseModel):
    id: Optional[int] = None
    name: str
    email: str
    created_at: Optional[str] = None

class Order(BaseModel):
    id: Optional[int] = None
    user_id: int
    product: str
    quantity: int
    price: float
    status: str = "pending"
    created_at: Optional[str] = None

class OrderStatusUpdate(BaseModel):
    status: str

class ReportRequest(BaseModel):
    start_date: str
    end_date: str
    metrics: List[str]

# In-memory data storage
users_db = [
    {"id": 1, "name": "Alice Johnson", "email": "alice@example.com", "created_at": "2024-01-15T10:30:00Z"},
    {"id": 2, "name": "Bob Smith", "email": "bob@example.com", "created_at": "2024-01-20T14:15:00Z"},
    {"id": 3, "name": "Charlie Brown", "email": "charlie@example.com", "created_at": "2024-02-01T09:45:00Z"}
]

orders_db = [
    {"id": 1, "user_id": 1, "product": "Laptop", "quantity": 1, "price": 999.99, "status": "completed", "created_at": "2024-02-10T11:00:00Z"},
    {"id": 2, "user_id": 1, "product": "Mouse", "quantity": 2, "price": 25.99, "status": "pending", "created_at": "2024-02-15T16:30:00Z"},
    {"id": 3, "user_id": 2, "product": "Keyboard", "quantity": 1, "price": 79.99, "status": "shipped", "created_at": "2024-02-20T13:20:00Z"},
    {"id": 4, "user_id": 3, "product": "Monitor", "quantity": 1, "price": 299.99, "status": "pending", "created_at": "2024-02-25T10:15:00Z"}
]

# Users endpoints
@app.get("/users")
def get_users():
    return {"users": users_db}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    user = next((u for u in users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.post("/users")
def create_user(user: User):
    new_id = max([u["id"] for u in users_db]) + 1 if users_db else 1
    new_user = {
        "id": new_id,
        "name": user.name,
        "email": user.email,
        "created_at": datetime.now().isoformat() + "Z"
    }
    users_db.append(new_user)
    return new_user

@app.put("/users/{user_id}")
def update_user(user_id: int, user: User):
    existing_user = next((u for u in users_db if u["id"] == user_id), None)
    if not existing_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    existing_user.update({
        "name": user.name,
        "email": user.email
    })
    return existing_user

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    global users_db
    users_db = [u for u in users_db if u["id"] != user_id]
    return {"message": "User deleted successfully"}

# Orders endpoints
@app.get("/orders")
def get_orders():
    return {"orders": orders_db}

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@app.post("/orders")
def create_order(order: Order):
    # Validate user exists
    user = next((u for u in users_db if u["id"] == order.user_id), None)
    if not user:
        raise HTTPException(status_code=400, detail="User not found")
    
    new_id = max([o["id"] for o in orders_db]) + 1 if orders_db else 1
    new_order = {
        "id": new_id,
        "user_id": order.user_id,
        "product": order.product,
        "quantity": order.quantity,
        "price": order.price,
        "status": order.status,
        "created_at": datetime.now().isoformat() + "Z"
    }
    orders_db.append(new_order)
    return new_order

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, status_update: OrderStatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    valid_statuses = ["pending", "processing", "shipped", "completed", "cancelled"]
    if status_update.status not in valid_statuses:
        raise HTTPException(status_code=400, detail=f"Invalid status. Must be one of: {valid_statuses}")
    
    order["status"] = status_update.status
    return order

# Analytics endpoints
@app.get("/analytics/user-stats")
def get_user_stats():
    total_users = len(users_db)
    total_orders = len(orders_db)
    total_revenue = sum(o["price"] * o["quantity"] for o in orders_db)
    
    return {
        "total_users": total_users,
        "total_orders": total_orders,
        "total_revenue": round(total_revenue, 2),
        "average_order_value": round(total_revenue / total_orders if total_orders > 0 else 0, 2)
    }

@app.post("/analytics/report")
def generate_report(report_request: ReportRequest):
    # Simulate report generation
    return {
        "report_id": "RPT-001",
        "start_date": report_request.start_date,
        "end_date": report_request.end_date,
        "metrics": report_request.metrics,
        "status": "generated",
        "download_url": "/reports/RPT-001.pdf"
    }

if __name__ == "__main__":
    print("Starting Mock API Server on http://localhost:8000")
    print("API Documentation available at: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
