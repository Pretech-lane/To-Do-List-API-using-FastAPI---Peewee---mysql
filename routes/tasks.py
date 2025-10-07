from fastapi import APIRouter, HTTPException, status
from typing import List
from peewee import DoesNotExist
from models.task import Task
from schemas.task import TaskCreate, TaskUpdate, TaskResponse

# Create a router for task-related endpoints
router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate):
    
    task = Task.create(
        title=task_data.title,
        description=task_data.description,
        status='pending'
    )
    return task

@router.get("/", response_model=List[TaskResponse])
def get_all_tasks(skip: int = 0, limit: int = 100):
    
    tasks = Task.select().offset(skip).limit(limit)
    return list(tasks)

@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):
    
    try:
        task = Task.get_by_id(task_id)
        return task
    except DoesNotExist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )

@router.put("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_data: TaskUpdate):
    
    try:
        task = Task.get_by_id(task_id)
        
        # Update only the fields that are provided
        if task_data.title is not None:
            task.title = task_data.title
        if task_data.description is not None:
            task.description = task_data.description
        if task_data.status is not None:
            task.status = task_data.status
        
        task.save()
        return task
    except DoesNotExist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
   
    try:
        task = Task.get_by_id(task_id)
        task.delete_instance()
        
    except DoesNotExist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )

# @router.get("/status/{task_status}", response_model=List[TaskResponse])
# def get_tasks_by_status(task_status: str):
    
#     if task_status not in ['pending', 'completed']:
#         raise HTTPException(
#             status_code=status.HTTP_400_BAD_REQUEST,
#             detail="Status must be either 'pending' or 'completed'"
#         )
    
#     tasks = Task.select().where(Task.status == task_status)
#     return list(tasks)

