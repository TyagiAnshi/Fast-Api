from fastapi import FastAPI , Path ,HTTPException
import json
from pydantic import BaseModel

class Patient(BaseModel):
    name:str
    age:int
    gender:str
    contact_no:str
    city:str
    height:int
    bmi:float
    
app = FastAPI()

def load_data():
    with open('patient.json','r') as f:
        data = json.load(f)
        for index, patient in enumerate(data):patient["id"] = index + 1
        
    return data

@app.get('/')
def hello_world():
    return{"hello world"}

@app.get("/view_all")
def view_all():
    data = load_data()
    return data 

@app.post("/post_data")
def post_data():
    data = load_data()
    return [Patient(**patient) for patient in data]


@app.get('/pateint/{p_id}')
def view_patient(p_id:int):
    data = load_data()
    for patient in data:
        if patient.get('id') == p_id:
          return patient
        
    raise HTTPException(status_code=404,detail="patient not found")

            