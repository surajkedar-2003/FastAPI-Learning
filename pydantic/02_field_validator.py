
from pydantic import AnyUrl, BaseModel, EmailStr, Field, field_validator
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



    @field_validator('email')
    @classmethod
    def email_validator(cls, value):

        valid_domains = ['hdfc.com', 'icici.com']
        domain_name = value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError(f"Invalid email domain. Please use one of the following domains: {', '.join(valid_domains)}")
        return value

    @field_validator('name')
    @classmethod
    def name_validator(cls, value):
        if len(value) > 50:
            raise ValueError("Name must be less than or equal to 50 characters")
        return value

    #field validator work in two modes before and after by default it use after mode.
    

patient_info = {'name': 'John Doe', 'email': 'johndoe@hdfc.com', 'age': 30, 'weight': 70.5, 'married': True, 'allergies': ['peanuts', 'shellfish'], 'contact_info': {'phone': '123-456-7890'}, 'linkedin_url': 'https://www.linkedin.com/in/johndoe'}

patient = Patient(**patient_info)


