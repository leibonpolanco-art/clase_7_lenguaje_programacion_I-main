"""Capa de interfaz: solo se comunica con el service, nunca con el repository"""
import tkinter as tk
from tkinter import ttk, messagebox

from services.task_service import TaskService


class AppWindow(tk.Tk):
    def __init__(self, service: TaskService):
        super().__init__()
        self.service = service
        self.title("Tkinter con POO + Capas")
        self.geometry("600x450")

        self._crear_formulario()
        self._crear_tabla()
        self.cargar_tareas()

    def _crear_formulario(self):
        """Dos campos de entrada y el botón para crear"""
        tk.Label(self, text="Ingresa el título").pack(pady=(10, 0))
        self.entry_title = tk.Entry(self, width=40)
        self.entry_title.pack()

        tk.Label(self, text="Ingresa la descripción").pack(pady=(10, 0))
        self.entry_description = tk.Entry(self, width=40)
        self.entry_description.pack()

        tk.Button(self, text="Crear tarea", command=self.crear_tarea).pack(pady=10)

    def _crear_tabla(self):
        """Treeview para mostrar las tareas en forma de tabla"""
        columnas = ("id", "titulo", "descripcion")
        self.tree = ttk.Treeview(self, columns=columnas, show="headings")
        self.tree.heading("id", text="ID")
        self.tree.heading("titulo", text="Título")
        self.tree.heading("descripcion", text="Descripción")
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("titulo", width=200)
        self.tree.column("descripcion", width=300)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    def cargar_tareas(self):
        """Limpia la tabla y la llena con las tareas que da el service"""
        for fila in self.tree.get_children():
            self.tree.delete(fila)
        for t in self.service.get_all_tasks():
            self.tree.insert("", "end", values=(t.id, t.title, t.description))

    def crear_tarea(self):
        """Captura los campos, crea la tarea y refresca la tabla"""
        try:
            self.service.create_task(
                self.entry_title.get(), self.entry_description.get()
            )
        except ValueError as error:
            messagebox.showwarning("Datos incompletos", str(error))
            return
        self.entry_title.delete(0, tk.END)
        self.entry_description.delete(0, tk.END)
        self.cargar_tareas()
