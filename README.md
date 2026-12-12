# FastAPI Learning

This repository contains two FastAPI learning projects: a patient-management API and an API that serves a trained machine-learning model to predict an insurance premium category. It also includes examples for learning Pydantic.

## Run locally

From the project directory, create and activate a virtual environment in PowerShell, then install the dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Run one application at a time from the project directory:

```powershell
# Patient-management API
python -m uvicorn main:app --reload

# Machine-learning prediction API
python -m uvicorn app:app --reload
```

For either application, open `http://127.0.0.1:8000/docs` for Swagger UI or `http://127.0.0.1:8000/redoc` for ReDoc.

## Patient-management API

The patient-management application is defined in `main.py` and reads and writes fictional patient records in `patients.json`.

### Endpoints

- `GET /` — welcome message for the patient management system
- `GET /about` — API description
- `GET /view` — list all patient records
- `GET /view/{patient_id}` — get one patient by ID
- `GET /sort?sort_by=height&order=asc` — sort patient records by `height`, `weight`, or `bmi`; valid orders are `asc` and `desc`
- `POST /create` — create a patient record
- `PUT /update/{patient_id}` — update selected fields on an existing patient
- `DELETE /delete/{patient_id}` — delete an existing patient

The application automatically validates create and update requests and returns `400` or `404` responses for invalid IDs, fields, or operations.

### Patient model

The `Patient` Pydantic model accepts:

| Field | Type | Description |
|---|---|---|
| `id` | string | Unique patient identifier, for example `P001` |
| `name` | string | Patient name |
| `city` | string | Patient city |
| `age` | integer | Patient age |
| `gender` | string | `male`, `female`, or `other` |
| `height` | float | Height in meters |
| `weight` | float | Weight in kilograms |

The model also calculates:

- `bmi`: weight divided by height squared, rounded to two decimal places
- `verdict`: `Underweight`, `Normal weight`, `Overweight`, or `Obesity`, based on BMI

Create an example patient:

```json
{
  "id": "P007",
  "name": "John Doe",
  "city": "New York",
  "age": 30,
  "gender": "male",
  "height": 1.75,
  "weight": 70.5
}
```

Updates use `PatientUpdate`, so any combination of `name`, `city`, `age`, `gender`, `height`, and `weight` can be supplied. The patient ID cannot be changed through this endpoint.

## Machine-learning prediction API

The application in `app.py` serves an insurance premium category classifier trained in [`fastapi_ml_model.ipynb`](fastapi_ml_model.ipynb). The notebook reads `insurance.csv`, engineers features, trains and evaluates a scikit-learn pipeline, and saves the fitted pipeline as `model.pkl`. The API loads that saved model when the application starts and uses it to make predictions.

### Prediction endpoint

- `POST /predict` — validate user details, derive model features, and predict an insurance premium category

The request body requires:

| Field | Type | Constraints / accepted values |
|---|---|---|
| `age` | integer | Greater than 0 and less than 120 |
| `weight` | number | Greater than 0, in kilograms |
| `height` | number | Greater than 0 and less than 2.5, in meters |
| `income_lpa` | number | Greater than 0; annual income in lakhs per annum |
| `smoker` | boolean | Whether the user smokes |
| `city` | string | User's city |
| `occupation` | string | `retired`, `freelancer`, `student`, `government_job`, `business_owner`, `unemployed`, or `private_job` |

Example request:

```json
{
  "age": 30,
  "weight": 70.5,
  "height": 1.75,
  "income_lpa": 12.5,
  "smoker": false,
  "city": "Mumbai",
  "occupation": "private_job"
}
```

The API derives BMI, age group, lifestyle risk, and city tier from the submitted values, then passes those features with income and occupation to the model. A successful response has this shape:

```json
{
  "predicted_category": "Low"
}
```

The predicted category depends on the loaded model and input; the value above is an example. Run the API from the project directory so its relative paths to `model.pkl` resolve correctly.

## Project files

- `main.py` — FastAPI application and routes
- `app.py` — machine-learning prediction API
- `patients.json` — fictional sample records used by the API
- `fastapi_ml_model.ipynb` — notebook for feature engineering, model training, evaluation, and export
- `insurance.csv` — dataset used by the training notebook
- `model.pkl` — serialized trained scikit-learn pipeline used by the prediction API
- `requirements.txt` — Python dependencies
- `pydantic/` — Pydantic learning examples

Virtual environments, Python cache files, local environment variables, and local modernization tooling are excluded from Git.

## Pydantic learning

The examples in [`pydantic/`](pydantic/) demonstrate how Pydantic validates, transforms, and serializes Python data.

### 1. Pydantic basics

[`pydantic/01_pydantic_basics.py`](pydantic/01_pydantic_basics.py) introduces `BaseModel` and typed patient data.

- Create models by extending `BaseModel`.
- Declare required fields with built-in and custom types.
- Use `Optional`, `List`, and `Dict` for optional or collection fields.
- Apply constraints with `Field`, such as maximum string length and numeric bounds.
- Add field metadata such as titles, descriptions, and examples with `Annotated`.
- Validate specialized values with `EmailStr` and `AnyUrl`.
- Reject non-float values in strict fields with `strict=True`.

### 2. Field validators

[`pydantic/02_field_validator.py`](pydantic/02_field_validator.py) demonstrates custom validation for individual fields.

- Use `@field_validator` with `@classmethod` to validate a field.
- Validate values after Pydantic performs normal type validation.
- Raise `ValueError` with a clear validation message.
- Restrict email addresses to allowed domains.
- Check a name length that is not covered by a built-in type.
- Field validators can use `before` or `after` mode; the example uses the default `after` mode.

### 3. Model validators

[`pydantic/03_model_validator.py`](pydantic/03_model_validator.py) demonstrates validation that depends on multiple fields.

- Use `@model_validator(mode='after')` for a whole-model check.
- Access validated fields through the model instance.
- Enforce that patients older than 60 provide an `emergency_contact` entry.
- Return `self` after a successful model validation.

### 4. Computed fields

[`pydantic/04_computed_fields.py`](pydantic/04_computed_fields.py) shows how to calculate model values dynamically.

- Use `@computed_field` with `@property` to add a derived value.
- Calculate BMI from weight and height.
- Declare a return type for the computed property.
- Use the derived value as a normal model attribute.

### 5. Nested models

[`pydantic/05_nested_models.py`](pydantic/05_nested_models.py) demonstrates nested Pydantic models.

- Split reusable data structures into separate models.
- Use an `Address` model as the `address` field of `Patient`.
- Build nested objects with `Address(**address_info)`.
- Pydantic validates nested model data and exposes nested attributes directly.

### 6. Serialization

[`pydantic/06_serialization.py`](pydantic/06_serialization.py) demonstrates converting Pydantic models into dictionaries.

- Use `model_dump()` to serialize a model.
- Use `include` to return only selected fields.
- Use `exclude` to omit selected fields.
- Serialization converts nested models into dictionary output.
