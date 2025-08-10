from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
@app.get("/prodip/myfunc/add")
def add(a:int,b:int):
    return a+b


# print(add(3,4))

class subtractModel(BaseModel):
    a:int
    b:int


def substract(a:int,b:int):
    return a-b
@app.post("/subtract")
def substract_model(model:subtractModel):
    return substract(model.a,model.b)