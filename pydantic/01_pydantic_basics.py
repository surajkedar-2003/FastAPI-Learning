
from pydantic import AnyUrl, BaseModel, EmailStr, Field
from typing import Annotated, List, Dict, Optional

class Patient(BaseModel):
    #all the fields are by default required, but we can make them optional by using Optional from typing module


    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='give the name of the patient in less than 50 chars', example='John Doe')] # we are using Annotated from typing module to add metadata to the name field and ensure that it is a string with a maximum length of 50 characters


    age: int = Field(gt=0, lt=120) # we are using Field from pydantic to validate the age field and ensure that it is greater than 0 and less than or equal to 120

    email: EmailStr # we are using EmailStr from pydantic to validate the email field and ensure that it is a valid email address
    linkedin_url: AnyUrl # we are using AnyUrl from pydantic to validate the linkedin_url field and ensure that it is a valid URL

    weight: Annotated[float, Field(gt=0, strict=True)]

    
    married: Optional[bool] # we are using Optional because this field might not be provided
    allergies: Optional[List[str]]  = None # we are using List because we want to check the type of the allergies attribute and ensure that it is a list of strings
    contact_info: Dict[str, str]

def insert_patient_data(patient: Patient):
    # Here you would insert the patient data into a database or perform other operations
    print(f"Inserting patient data: Name - {patient.name}, Age - {patient.age}")

def update_patient_data(patient: Patient):
    # Here you would update the patient data in a database or perform other operations
    print(f"Updating patient data: Name - {patient.name}, Age - {patient.age}")

patient_info = {'name': 'John Doe', 'email': 'johndoe@example.com', 'age': 30, 'weight': 70.5, 'married': True, 'allergies': ['peanuts', 'shellfish'], 'contact_info': {'phone': '123-456-7890'}, 'linkedin_url': 'https://www.linkedin.com/in/johndoe'}

patient = Patient(**patient_info)

insert_patient_data(patient)
update_patient_data(patient)
