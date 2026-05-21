from fastapi import APIRouter, HTTPException, status

from datetime import datetime, timezone

from uuid import UUID

from app.schemas import Task, TaskUpdate
from app.models import tasks


router = APIRouter()


@router.get("/tasks", response_model=list[Task])
async def get_tasks() -> list[Task]:
    return list(tasks.values())

@router.get("/tasks/{task_id}", response_model=Task)
async def get_task(task_id: UUID) -> Task:
    task = tasks.get(task_id)

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found."
        )

    return task


@router.post(
    "/tasks",
    status_code=status.HTTP_201_CREATED,
    response_model=Task
)
async def create_task(task: Task) -> Task:
    tasks[task.id] = task
    return task


@router.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_task(task_id: UUID) -> None:
    if task_id not in tasks:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found."
        )

    del tasks[task_id]


@router.patch("/tasks/{task_id}", response_model=Task)
async def update_task(task_id: UUID, task_update: TaskUpdate) -> Task:
    existing_task = tasks.get(task_id)

    if existing_task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found."
        )

    update_data = task_update.model_dump(exclude_unset=True)

    update_data["updated_at"] = datetime.now(timezone.utc)

    updated_task = existing_task.model_copy(update=update_data)

    tasks[task_id] = updated_task

    return updated_task