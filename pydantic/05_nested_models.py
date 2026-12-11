
from pydantic import BaseModel


class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str


class Patient(BaseModel):    
    name: str
    age: int
    gender: str
    address: Address


address_info = {
    'street': '123 Main St',
    'city': 'Anytown',
    'state': 'CA',
    'zip_code': '12345'
}


address = Address(**address_info)

patient_info = {
    'name': 'John Doe',
    'age': 30,
    'gender': 'Male',
    'address': address
}

patient = Patient(**patient_info)


print(f"Patient Name: {patient.name}")
print(f"Patient Age: {patient.age}")
print(f"Patient Gender: {patient.gender}")
print(f"Patient Address: {patient.address.street}, {patient.address.city}, {patient.address.state} {patient.address.zip_code}")