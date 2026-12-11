 
from pydantic import AnyUrl, BaseModel, EmailStr, computed_field
from typing import List, Dict

class Patient(BaseModel):
    
    name: str


    age: int

    email: EmailStr

    weight: float
    height: float

    married: bool
    allergies: List[str]
    contact_info: Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight / (self.height / 100) ** 2

    

def update_patient_data(patient: Patient):
    #Here you would update the patient data in a database or perform other operations
    print(f"Updating patient data: Name - {patient.name}, Age - {patient.age}")
    print(f"Body Mass Index - {patient.bmi}")


patient_info = {'name': 'John Doe', 'email': 'johndoe@hdfc.com', 'age': 30, 'weight': 70.5, 'height': 175.0, 'married': True, 'allergies': ['peanuts', 'shellfish'], 'contact_info': {'phone': '123-456-7890'}}

patient = Patient(**patient_info)

update_patient_data(patient)



