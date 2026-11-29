from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):  # Schema of the data
    
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: list[str]
    contact_details: Dict[str, str]   # The str provide further validation of data.
    
    # For field validation,we will include a decorator called @field_validator. This decorator is used to validate the fields of a Pydantic model. It allows you to define custom validation logic for specific fields in the model. The decorated method will be called during model initialization, and it can raise validation errors if the field value does not meet the specified criteria.
    @field_validator('email')
    @classmethod   # classmethod decorator is used to define a method that belongs to the class rather than an instance of the class. It allows you to call the method on the class itself, without needing to create an instance of the class.
    def validate_email(cls, value):
        valid_domains = ['sims.com', 'luqman.com', 'shifa.com']
        
        domain_names = value.split('@')[-1] # [-1] is used to get the last element of the list, which is the domain name.
        
        if domain_names not in valid_domains:
            raise ValueError(f"Invalid email domain. Allowed domains are: {', '.join(valid_domains)}")
        
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.title()  # Convert the name to title case (capitalize the first letter of each word)
    
    @field_validator('age', mode='after')
    # The mode parameter specifies when the validation should occur. In this case, it is set to 'before', meaning the validation will be performed before any other validations on the field.
    # If it is set to 'after', the validation will be performed after all other validations on the field have been completed.
    @classmethod
    def validate_age(cls, value):
        if 0<value<100: 
            return value
        else: 
            raise ValueError("Age must be between 0 and 100")
        
def update_patient_info(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)

    print('Updated patient info into the database')
    
    
patient_info = {'name': 'john doe', 'email': 'abs@sims.com', 'age': 30, 'weight': 70.5, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details': {'email': 'abs@sims.com'}}

patient_1 = Patient(**patient_info)

update_patient_info(patient_1)