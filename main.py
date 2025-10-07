from fastapi import FastAPI
from config.database import connect_db, disconnect_db, create_tables
from routes.tasks import router as tasks_router

# Create FastAPI application instance
app = FastAPI(
    title="To-Do List API",
    description="A simple REST API for managing tasks using FastAPI and Peewee",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)



# Database lifecycle events
@app.on_event("startup")
def startup_event():
    """Run when the application starts"""
    connect_db()
    create_tables()

@app.on_event("shutdown")
def shutdown_event():
    """Run when the application stops"""
    disconnect_db()

# Include routers
app.include_router(tasks_router)

# Root endpoint
@app.get("/", tags=["Root"])
def root():
    """Welcome endpoint"""
    return {
        "message": "Welcome to To-Do List API",
        "documentation": "/docs",
        "endpoints": {
            "POST /tasks": "Create a new task",
            "GET /tasks": "Get all tasks",
            "GET /tasks/{task_id}": "Get task by ID",
            "PUT /tasks/{task_id}": "Update a task",
            "DELETE /tasks/{task_id}": "Delete a task",
        }
    }
