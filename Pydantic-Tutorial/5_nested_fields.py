from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str
    
class Patient(BaseModel):  # Schema of the data
    name: str
    age: int
    email: EmailStr
    weight: float
    married: bool
    allergies: list[str]
    contact_details: Dict[str, str]   # The str provide further validation of data.
    address: Address  # Nested field of type Address
    
def update_patient_info(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print(f"Address: {patient.address.street}, {patient.address.city}, {patient.address.state} {patient.address.zip_code}")

    print('Updated patient info into the database')
    
address_info = {'street': '123 Main St', 'city': 'New York', 'state': 'NY', 'zip_code': '10001'}

patient_info = {'name': 'john doe', 'email': 'john.doe@example.com', 'age': 30, 'weight': 70.5, 'married': True, 'allergies': ['peanuts'], 'contact_details': {'phone': '123-456-7890'}, 'address': address_info}

address_1 = Address(**address_info)

patient_1 = Patient(**patient_info)

update_patient_info(patient_1)