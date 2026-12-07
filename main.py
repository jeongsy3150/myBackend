# ex1-backend/main.py
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root() -> dict:
    return {"Hello": "첫번째 배포"}


@app.get("/echo")
def read_echo(echo: str) -> dict:
    return {"Hello": echo}


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
    