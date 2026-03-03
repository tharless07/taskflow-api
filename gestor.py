from sqlalchemy.orm import Session
from database import SessionLocal
from models import Tarea


class GestorTareas:

    def obtener_tareas(self):
        db: Session = SessionLocal()
        try:
            return db.query(Tarea).all()
        finally:
            db.close()

    def agregar_tarea(self, titulo: str):
        db: Session = SessionLocal()
        try:
            nueva_tarea = Tarea(titulo=titulo)
            db.add(nueva_tarea)
            db.commit()
            db.refresh(nueva_tarea)
            return nueva_tarea
        finally:
            db.close()

    def marcar_completada(self, tarea_id: int):
        db: Session = SessionLocal()
        try:
            tarea = db.query(Tarea).filter(Tarea.id == tarea_id).first()
            if not tarea:
                return False
            tarea.completada = True
            db.commit()
            return True
        finally:
            db.close()

    def eliminar_tarea(self, tarea_id: int):
        db: Session = SessionLocal()
        try:
            tarea = db.query(Tarea).filter(Tarea.id == tarea_id).first()
            if not tarea:
                return False
            db.delete(tarea)
            db.commit()
            return True
        finally:
            db.close()