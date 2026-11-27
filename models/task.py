"""Esta clase modela los datos de una tarea"""
from dataclasses import dataclass


# Decorador -> Genera automáticamente __init__, __repr__, etc.
@dataclass
class Task:
    id: int
    title: str
    description: str
