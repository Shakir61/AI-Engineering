from pydantic import BaseModel, ValidationError, Field, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):  # Schema of the data
    
    name: str
    age: int
    email: str
    weight: float
    allergies: list[str]
    contact_details: Dict[str, str]   # The str provide further validation of data.
    
    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency_contact' not in model.contact_details:
            raise ValueError("Emergency contact is required for patients above 60 years old.")
        return model

def update_patient_info(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.weight)
    print(patient.allergies)
    print(patient.contact_details)

    print('Updated patient info into the database')
    
patient_info = {'name': 'john doe', 'email': 'abs@sims.com', 'age': 65, 'weight': 70.5, 'allergies': ['pollen', 'dust'], 'contact_details': {'email': 'abs@sims.com', 'emergency_contact': '123-456-7890'}}

patient_1 = Patient(**patient_info)

update_patient_info(patient_1)