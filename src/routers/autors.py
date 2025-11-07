from fastapi import APIRouter
from src.models.autor import Autor


router = APIRouter(prefix="/authors", tags=["authors"])


@router.post("")
async def create_author(author: Autor):
    return {"message", f"Autor Criado com sucesso {author.model_dump_json()}"}
