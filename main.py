from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="airebels-aga API", version="1.0.0")


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float


@app.get("/")
def root():
    return {"message": "Welcome to airebels-aga API"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    return {"item_id": item_id, "name": f"Item {item_id}"}


@app.post("/items")
def create_item(item: Item):
    return {"message": "Item created", "item": item}
