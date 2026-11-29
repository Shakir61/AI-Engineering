from pydantic import BaseModel, ValidationError, computed_field, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):  # Schema of the data
    name: str
    age: int
    email: str
    weight: float
    height: float
    allergies: list[str]
    contact_details: Dict[str, str]   # The str provide further validation of data.
    
    @computed_field
    @property     # The @property decorator is used to define a computed property in a class. It allows you to define a method that can be accessed like an attribute, without the need to call it as a function. This is useful for creating read-only properties that are derived from other attributes of the class.
    def calculate_bmi(self) -> float: 
        bmi = round(self.weight / (self.height ** 2), 2) # Round the BMI value to 2 decimal places
        return bmi
    
    
def update_patient_info(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.weight)
    print(patient.height)
    print(patient.allergies)
    print(patient.contact_details)
    print(f"Calculated BMI: {patient.calculate_bmi}")  # Access the computed property

    print('Updated patient info into the database')
    
patient_info = {'name': 'john doe', 'email': 'john.doe@example.com', 'age': 30, 'weight': 70.5, 'height': 1.75, 'allergies': ['peanuts'], 'contact_details': {'phone': '123-456-7890', 'address': '123 Main St'}}
patient = Patient(**patient_info)
update_patient_info(patient)