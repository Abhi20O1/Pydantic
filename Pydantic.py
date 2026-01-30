from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated

class Address(BaseModel):
    city : str
    state : str
    pin : int

class Patient(BaseModel):
    name : str 
    email : str
    address : Address
    linkdin : AnyUrl # data_val
    age : int
    weight: float
    height: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domain = ['hdfc.com', 'icici.com']
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domain:
            raise ValueError('Not a value domain')
        return value

    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value
    
    @model_validator(mode='after')
    def validator_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in  model.contact_details:
            raise ValueError('Patients older than 60 must have emergency contact')
        return model
    
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi

def insert_patient_data(patient:Patient):
    print(patient.name)
    print(patient.email)
    print(patient.address)
    print(patient.address.city)
    print(patient.linkdin)
    print(patient.age)
    print(patient.weight)
    print(patient.height)
    print(patient.bmi)
    print(patient.married)
    print(*patient.allergies)
    print(patient.contact_details)
    print('inserted')

address_dict = {'city':'guragaun', 'state':'haryana', 'pin': '122001'}

address1 = Address(**address_dict)

patient_info = {'name':'Abhi', 'email':'abc@hdfc.com' ,'linkdin':'http://linkdin.com' ,'age': '30', 'address':address1, 'weight': 75.2, 'height': 1.72, 'married':True ,'allergies':['pollen', 'dust'], 'contact_details': {'phone':'123456789', 'emergency':'987654321'}}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)