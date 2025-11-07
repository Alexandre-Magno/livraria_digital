from pydantic import BaseModel


class Autor(BaseModel):
    nome: str
    email: str
    description: str
