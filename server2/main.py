from pathlib import Path
from fastapi import FastAPI
from pydantic import BaseModel
import json


# port 8001
DB_PATH = Path("data\shopping_list.json")
app = FastAPI()


class Item(BaseModel):
    id:str
    name: str
    quantity: int


@app.get("/items")
def get_items():
    with DB_PATH.open("r", encoding="utf-8") as f:
        data = json.load(f)     

    return data                      


@app.post("/items/")
def create_item(item: Item):
    with DB_PATH.open("r", encoding="utf-8") as f:
        data = json.load(f)         

    data.append(item)

    with DB_PATH.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    return {"message": "Item created successfully", "item": item}





# python -m uvicorn server1.main:app --host 0.0.0.0 --port 8001 --reload
