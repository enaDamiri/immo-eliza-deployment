#-----------------------(FastAPI)------------------------------
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from predict import predict
from fastapi import Body


app = FastAPI()

class PropertyInput(BaseModel):
    Postal_code: int 
    Locality_name: str
    Type_of_property: str
    Subtype_of_property: Optional[str] = None
    State_of_building: str
    Property_Category: str
    Living_area: float
    Number_of_rooms: int
    Garden: int 
    Garden_Surface: float
    Terrace: int 
    Terrace_Surface: float
    Number_of_facades: int  
    Equipped_kitchen: Optional[bool] = False
    Furnished: Optional[bool] = False
    Open_fire: Optional[bool] = False
    Swimming_pool: Optional[bool] = False
 
    
    
@app.get("/")
def root():
    return {"status": "alive"}

@app.post("/predict")
def make_prediction(property: PropertyInput = Body(...)):
    try:
        data =  property.dict()
        prediction = predict(data)
        return {"prediction": prediction, "status_code": 200}
    except Exception as e:
        return {"error": str(e), "status_code": 400}