import json
from typing import Optional
from fastapi.responses import JSONResponse
from typing_extensions import Annotated, Literal
from fastapi import FastAPI, HTTPException, Path, Query
from pydantic import BaseModel, Field, computed_field

app = FastAPI()

def load_data():
    with open("patients.json", "r") as file:
        data = json.load(file)
    return data


@app.get("/")
def hello():
    return {"message": "Patient Management System API"}

# To run the FastAPI application, use the command:
# uvicorn main:app --reload   --reload	Automatically restarts the server when you modify your code.


@app.get("/about")
def about():
    return {"message": "A fully functional Patient Management System APIs to manage patient records, appointments, and medical history."}


# it automatically create documentation for your API endpoints. You can access the interactive API documentation at:
# http://localhost:8000/docs  we can interact with the API endpoints directly from the documentation page.


@app.get("/view")
def view():
    data = load_data()
    return data


#path paramters
@app.get("/view/{patient_id}")
def view_patient(patient_id: str = Path(..., description="The ID of the patient to retrieve", example="P001")):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    return {"message": "Patient not found"}


#sorting patients based on height, weight, and bmi

@app.get("/sort")
def sort_patients(sort_by: str = Query(..., description="sort on the basis of height, weight bmi"), order: str = Query("asc", description="sort order")):
    valid_fields = ['height', 'weight', 'bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field. Valid fields are: {valid_fields}")

    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail="Invalid order. Valid orders are: 'asc' or 'desc'")

    data = load_data()
    sort_order = 'asc' if order == 'asc' else 'desc'
    sorted_data = sorted(data.items(), key=lambda x: x[1].get(sort_by), reverse=(order == sort_order == 'desc'))
    return sorted_data


#validation of patient data using Pydantic models

class Patient(BaseModel):
    id: Annotated[str, Field(..., description="The unique identifier for the patient", example="P001")]
    name: Annotated[str, Field(..., description="The name of the patient", example="John Doe")]
    city: Annotated[str, Field(..., description="The city where the patient resides", example="New York")]
    age: Annotated[int, Field(..., description="The age of the patient", example=30)]
    gender: Annotated[Literal["male", "female", "other"], Field(..., description="The gender of the patient", example="Male")]
    height: Annotated[float, Field(..., description="The height of the patient in meters", example=1.75)]
    weight: Annotated[float, Field(..., description="The weight of the patient in kilograms", example=70.5)]


    @computed_field
    @property
    def bmi(self) -> float:
        """Calculate the Body Mass Index (BMI) of the patient."""
        return round(self.weight / (self.height ** 2), 2)

    @computed_field
    @property
    def verdict(self) -> str:
        """Determine the health verdict based on the BMI."""
        bmi_value = self.bmi
        if bmi_value < 18.5:
            return "Underweight"
        elif 18.5 <= bmi_value < 24.9:
            return "Normal weight"
        elif 25 <= bmi_value < 29.9:
            return "Overweight"
        else:
            return "Obesity"


#create patient record

@app.post("/create")
def create_patient(patient: Patient):
    data = load_data()
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient with this ID already exists.")
    data[patient.id] = patient.dict()
    with open("patients.json", "w") as file:
        json.dump(data, file, indent=4)
    return JSONResponse(status_code=201, content={"message": "Patient created successfully."})



#update patient record

#we have to create new pydantic model for update because we want to make all fields optional for update operation

class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(None, description="The name of the patient", example="John Doe")]
    city: Annotated[Optional[str], Field(None, description="The city where the patient resides", example="New York")]
    age: Annotated[Optional[int], Field(None, description="The age of the patient", example=30)]
    gender: Annotated[Optional[Literal["male", "female", "other"]], Field(default=None, description="The gender of the patient", example="Male")]
    height: Annotated[Optional[float], Field(None, description="The height of the patient in meters", example=1.75)]
    weight: Annotated[Optional[float], Field(None, description="The weight of the patient in kilograms", example=70.5)]

#update endpoint

@app.put("/update/{patient_id}")
def update_patient(patient_id: str, patient_update: PatientUpdate):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found.")

    existing_patient_data = data[patient_id]

    updated_patient_info = patient_update.model_dump(exclude_unset=True)

    for key, value in updated_patient_info.items():
        existing_patient_data[key] = value

    existing_patient_data['id'] = patient_id

    existing_pydantic_info = Patient(**existing_patient_data)  # Validate the updated data using the Patient model

    existing_patient_data = existing_pydantic_info.model_dump(exclude='id')

    data[patient_id] = existing_patient_data

    with open("patients.json", "w") as file:
        json.dump(data, file, indent=4)

    return JSONResponse(status_code=200, content={"message": "Patient updated successfully."})



#delete patient record

@app.delete("/delete/{patient_id}")
def delete_patient(patient_id: str):
    data = load_data()
    if patient_id in data:
        del data[patient_id]
        with open("patients.json", "w") as file:
            json.dump(data, file, indent=4)
        return JSONResponse(status_code=200, content={"message": "Patient deleted successfully."})
    return JSONResponse(status_code=404, content={"message": "Patient not found"})