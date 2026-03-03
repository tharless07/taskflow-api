from fastapi import FastAPI, HTTPException
from gestor import GestorTareas
from schemas import TareaCrear, TareaResponse
from typing import List

app = FastAPI()
gestor = GestorTareas()


@app.get("/tareas", response_model=List[TareaResponse])
def obtener_tareas():
    return gestor.obtener_tareas()


@app.post("/tareas", response_model=TareaResponse)
def crear_tarea(tarea: TareaCrear):
    return gestor.agregar_tarea(tarea.titulo)


@app.put("/tareas/{tarea_id}")
def completar_tarea(tarea_id: int):
    if gestor.marcar_completada(tarea_id):
        return {"mensaje": "Tarea completada"}
    raise HTTPException(status_code=404, detail="Tarea no encontrada")


@app.delete("/tareas/{tarea_id}")
def eliminar_tarea(tarea_id: int):
    if gestor.eliminar_tarea(tarea_id):
        return {"mensaje": "Tarea eliminada"}
    raise HTTPException(status_code=404, detail="Tarea no encontrada")