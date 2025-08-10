from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class MultiplyToNumbers(BaseModel):
    a:int
    b:int
def multiply(a,b):
    return a*b

@app.post('/multiply')
def multiply_model(model:MultiplyToNumbers):
    return multiply(model.a,model.b)