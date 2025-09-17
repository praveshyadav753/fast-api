from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
app = FastAPI()
app.title = "My FastAPI Application"
app.version = "1.0.0"
app.description = "This is a sample FastAPI application the understand the fastapi."

class Item(BaseModel):
    name:str
    description:str=None
    comments:str=None
    id:int=None
    
@app.get("/")
def start():
    return {"message":"Hello World"}

@app.get("/items/{item_id}")
def get_item(item_id:int):
    return {"item_id":item_id,"message":"Item fetched successfully",}

@app.get("/items/")
def get_filtered_items(item_id:int=0,limit:int=10,sort:Optional[str]=None):
    return {"item_id":item_id,"limit":limit,"message":"Filtered items fetched successfully"}



@app.post("/items/")
def create_item(item:Item):
    return {"item":item,"message":f"Item created successfully as {item.name}"}      #using pydantic model for the request body