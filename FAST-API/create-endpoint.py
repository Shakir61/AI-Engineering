from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal
import json
from typing import Optional

app = FastAPI()

class Patient(BaseModel):
    id: Annotated[str, Field(..., description="Unique identifier for the patient", examples=["P001"])]
    name: Annotated[str, Field(..., description="Name of the patient", examples=["Sarah Ahmed"])]
    city: Annotated[str, Field(..., description="City of residence", examples=["Cairo"])]
    age: Annotated[int, Field(..., gt=0, lt=100, description="Age of the patient", examples=[28])]
    gender: Annotated[Literal["Male", "Female", "Other"], Field(..., description="Gender of the patient", examples=["Female"])]
    weight: Annotated[float, Field(..., description="Weight of the patient in kg", examples=[58.0])]
    height: Annotated[float, Field(..., gt=0, description="Height of the patient in m", examples=[1.65])]
    
    @computed_field
    @property
    def bmi(self) -> float: 
        """Calculate the Body Mass Index (BMI) of the patient."""
        bmi = round(self.weight / (self.height ** 2), 2)
        return bmi
    
    @computed_field
    @property
    def verdict(self) -> str: 
        if self.bmi < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi < 24.9:
            return "Normal weight"
        elif 25 <= self.bmi < 29.9:
            return "Overweight"
        else:
            return "Obesity"
        
class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(description="Name of the patient", examples=["Sarah Ahmed"])]
    city: Annotated[Optional[str], Field(description="City of residence", examples=["Cairo"])]
    age: Annotated[Optional[int], Field(gt=0, lt=100, description="Age of the patient", examples=[28])]
    gender: Annotated[Literal["Male", "Female", "Other"], Field(description="Gender of the patient", examples=["Female"])]
    weight: Annotated[Optional[float], Field(description="Weight of the patient in kg", examples=[58.0])]
    height: Annotated[Optional[float], Field(gt=0, description="Height of the patient in m", examples=[1.65])]
def load_data():    # In this function we will load the patients.json data in a variable and return it
    with open('patients.json', 'r') as file:
        data = json.load(file)
    return data

def save_data(data):
    with open('patients.json', 'w') as f:
        json.dump(data, f)  
               
@app.post('/create')
def create_patient(patient: Patient):
    # load the existing data: 
    patient_data = load_data()  # Function to load existing patient data
    
    # check if the patient already exists in the database
    if patient.id in patient_data: 
        raise HTTPException(status_code=400, detail="Patient with this ID already exists.")
    
    # if not, add the new patient to the database
    patient_data[patient.id] = patient.model_dump(exclude = "id")
    
    # save into json file: 
    save_data(patient_data)  # Function to save updated patient data
    
    return JSONResponse(status_code=201, content={'message': 'Patient created successfully', 'patient': patient.model_dump()})
        
    