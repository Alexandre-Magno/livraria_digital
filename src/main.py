from fastapi import FastAPI
from http import HTTPStatus
from src.routers.autors import router


app = FastAPI()


app.include_router(router)


@app.get("/health", status_code=HTTPStatus.OK)
def read_root():
    return {"status": "ok"}
