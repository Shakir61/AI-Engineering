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
    gender: str = 'male'  # Default value for gender field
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

temp_1 = patient_1.model_dump()  # Convert the Pydantic model to a dictionary
print(temp_1)
print(type(temp_1))  # Output: <class 'dict'>

temp_2 = patient_1.model_dump_json()  # Convert the Pydantic model to a JSON string
print(temp_2)  
print(type(temp_2))  # Output: <class 'str'>

temp_3 = patient_1.model_dump(include={'name', 'age'})  # Convert the Pydantic model to a dictionary, including only the specified fields
print(temp_3)

temp_4 = patient_1.model_dump(exclude={'contact_details'})  # Convert the Pydantic model to a dictionary, excluding the specified fields
print(temp_4)

temp_5 = patient_1.model_dump(exclude_unset=True)  # Convert the Pydantic model to a dictionary, excluding unset fields
print(temp_5)