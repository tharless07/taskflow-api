from pydantic import BaseModel


class TareaBase(BaseModel):
    titulo: str


class TareaCrear(TareaBase):
    pass


class TareaResponse(TareaBase):
    id: int
    completada: bool

    class Config:
        orm_mode = True