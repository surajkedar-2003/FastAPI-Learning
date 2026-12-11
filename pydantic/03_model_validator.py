 
from pydantic import AnyUrl, BaseModel, EmailStr, Field, model_validator
from typing import Annotated, List, Dict, Optional

class Patient(BaseModel):
    
    name: str


    age: int

    email: EmailStr 
    linkedin_url: AnyUrl 

    weight: Annotated[float, Field(gt=0, strict=True)]

    
    married: bool
    allergies: Optional[List[str]]  = None
    contact_info: Dict[str, str]

    @model_validator(mode='after')
    def validate_emergency_contact(self):
        if self.age > 60 and 'emergency_contact' not in self.contact_info:
            raise ValueError(
                "Emergency contact is required for patients over 60 years old."
            )
        return self
       


patient_info = {'name': 'John Doe', 'email': 'johndoe@hdfc.com', 'age': 30, 'weight': 70.5, 'married': True, 'allergies': ['peanuts', 'shellfish'], 'contact_info': {'phone': '123-456-7890'}, 'linkedin_url': 'https://www.linkedin.com/in/johndoe'}

patient = Patient(**patient_info)


