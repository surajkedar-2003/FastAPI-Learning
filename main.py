import json
from fastapi import FastAPI, HTTPException, Path, Query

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