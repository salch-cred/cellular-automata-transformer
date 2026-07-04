from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from src.model import CellularTransformer
app = FastAPI()
transformer = CellularTransformer()
class StateData(BaseModel):
    states: List[int]
@app.post("/step")
def step(data: StateData):
    import numpy as np
    res = transformer.step(np.array(data.states))
    return {"states": res.tolist()}