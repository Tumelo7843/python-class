from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class item(BaseModel):
    text:str
    is_done:bool =False

toDoLIST = []

@app.get("/items" , response_model=list[item])
def getList():
    return toDoLIST

@app.post("/items")
def addItem(item:item):
    toDoLIST.append(item)
    return {'item added ': item}

@app.delete("/items/{item_id}")
def delete_item(item_id:int):
    toDoLIST.pop(item_id)
    return{"item deleted"}

@app.put("/items/{item_id}",response_model=item)
def update_item(item_id:int, item:item):
    toDoLIST[item_id] = item
    return item



