from pydantic import BaseModel,EmailStr,Field,field_validator,model_validator,computed_field
from typing import List,Dict,Optional,Annotated
from fastapi import FastAPI,HTTPException


class Patient(BaseModel):
    name: str
    age: Annotated[Optional[int],Field(default=20,description="Age should be greater than 18 and less than 70",examples=25)]
    weight : float = Field(strict=True)
    height : float = Field(strict=True)
    married : Annotated[Optional[bool],Field(default=False,description='Enter True if you are married',examples='True')]
    email: str
    allergies : Optional[List[str]] = None
    contact_details: Dict[str,str]


    @field_validator('age')
    @classmethod
    def validate_age(cls,value):
        if 0 < value < 100:
            return value
        raise HTTPException(status_code=400,detail='Age should be in between 0 and 100')
    
    @field_validator('email')
    @classmethod
    def email_validate(cls,value):
        valid_domains = ['hdfc.com','icici.com']
        domain = value.split('@')[-1]
        if domain not in valid_domains:
            raise HTTPException(status_code=400,detail='Account should be avialable in hdfc or icici')
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls,value):
        return value.upper()
    
    @model_validator(mode='after')
    def contact_validate(self):
        if self.age > 60 and 'emergency_contact' not in self.contact_details:
            raise HTTPException(status_code=400,detail="Patient older than 60 must have an emergency contact ")
        return self
    
    @computed_field
    @property
    def bmi(self)-> float:
        bmi_val = self.weight/(self.height **2)
        return bmi_val
    
    @computed_field
    @property
    def verdict(self)->str:
        if self.bmi < 18:
            result = 'Underweight'
        elif self.bmi < 25:
            result = 'Normal'
        else:
            result = 'Overweight'
        return result

def insert_patient(patient: Patient):
    print(f"Name is --",patient.name)
    print(f"Age is --",patient.age)
    print(f"Weight is --",patient.weight)
    print(f"Allergies --",patient.allergies)
    print(f"Allergies --",patient.allergies)
    print(f"Is_married -",patient.married)
    print(f"Email is -",patient.email)
    print(f"BMI is -",patient.bmi)
    print(f"Verdict  -",patient.verdict)
    print("Data is inserted to the Database")

patient_data = {'name':'Vivek','age':70,'height':1.5,'weight':45,'contact_details':{'emergency_contact':'987654321','phno':'98765432','address':'Noida'},'email':'chandan@hdfc.com'}
patient1 = Patient(**patient_data)  # Performing Validation
insert_patient(patient1)


def update_patient(patient:Patient):
    print("Data is updated successfully")
  
update_patient(patient1)
