"""Capa de datos: guarda y devuelve las tareas (en memoria)"""
from models.task import Task


class TaskRepository:
    def __init__(self):
        # Lista que simula la base de datos
        self._tasks: list[Task] = [
            Task(1, "Estudiar Python", "Repasar POO y Tkinter"),
            Task(2, "Hacer tarea", "Terminar la Actividad 5"),
        ]
        self._next_id = 3

    def get_all(self) -> list[Task]:
        """Retorna todas las tareas"""
        return self._tasks

    def create(self, title: str, description: str) -> Task:
        """Crea una tarea nueva y la guarda"""
        task = Task(self._next_id, title, description)
        self._tasks.append(task)
        self._next_id += 1
        return task
