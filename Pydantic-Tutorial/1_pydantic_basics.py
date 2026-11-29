from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):  # Schema of the data
    
    # name: str = Field(max = 50)
    name: Annotated[str, Field(max_length=50, title="Name of the Patient", description='Give the name of the patient'
                               , examples=['shakir', 'jhon'])]
    email: EmailStr
    age: int = Field(gt=0, lt=120)
    linkedIn_url: AnyUrl
    weight: Annotated[float, Field(gt=0, strict=True, description='Weight of the patient in kg', examples=[70.5, 80.2])]
    married: bool
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)] # for the list data type, import the list from typing 
                                          # module, the optional for selecting whether the field is required or not. and None is 
                                          # default value.
    contact_details: Dict[str, str]   # The str provide further validation of data.
    
def insert_patient_info(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    
    print('Inserted patient info into the database')
    
def update_patient_info(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)

    print('Updated patient info into the database')
       
patient_info = {'name': 'John Doe', 'email': 'abs@.com', 'age': 30, 'weight': 70.5, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details': {'email': 'john.doe@example.com', 'phone': '123-456-7890'}}

patient_1 = Patient(**patient_info) 

insert_patient_info(patient_1)
