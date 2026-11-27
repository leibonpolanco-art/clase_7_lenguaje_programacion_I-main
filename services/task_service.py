"""Capa de lógica: valida los datos y se comunica con el repository"""
from models.task import Task
from repositories.task_repository import TaskRepository


class TaskService:
    def __init__(self, repository: TaskRepository):
        self._repository = repository

    def get_all_tasks(self) -> list[Task]:
        """Retorna todas las tareas"""
        return self._repository.get_all()

    def create_task(self, title: str, description: str) -> Task:
        """Valida los campos y crea la tarea"""
        title = title.strip()
        description = description.strip()
        if not title or not description:
            raise ValueError("El título y la descripción son obligatorios.")
        return self._repository.create(title, description)
