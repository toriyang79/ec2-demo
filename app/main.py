from fastapi import FastAPI, Query
from pydantic import BaseModel
import os


class EchoIn(BaseModel):
    message: str


def create_app() -> FastAPI:
    app = FastAPI(title="EC2 Demo API", version=os.getenv("APP_VERSION", "0.1.0"))

    @app.get("/")
    def read_root():
        return {"hello": "world", "docs": "/docs"}

    @app.get("/healthz")
    def healthz():
        return {"status": "ok"}

    @app.get("/version")
    def version():
        return {"version": os.getenv("APP_VERSION", "0.1.0")}

    @app.get("/items/{item_id}")
    def read_item(item_id: int, q: str | None = Query(default=None, description="Optional query")):
        return {"item_id": item_id, "q": q}

    @app.post("/echo")
    def echo(body: EchoIn):
        return {"you_said": body.message}

    return app


app = create_app()

