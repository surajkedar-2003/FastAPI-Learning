# FastAPI Learning

A FastAPI patient-management API for learning route handlers, path parameters, query parameters, Pydantic models, and automatic API documentation. The API reads and writes fictional patient records in `patients.json`.

## Run locally

From the project directory, create and activate a virtual environment in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` for Swagger UI or `http://127.0.0.1:8000/redoc` for ReDoc.

## Endpoints

- `GET /` — welcome message for the patient management system
- `GET /about` — API description
- `GET /view` — list all patient records
- `GET /view/{patient_id}` — get one patient by ID
- `GET /sort?sort_by=height&order=asc` — sort patient records by `height`, `weight`, or `bmi`; valid orders are `asc` and `desc`
- `POST /create` — create a patient record
- `PUT /update/{patient_id}` — update selected fields on an existing patient
- `DELETE /delete/{patient_id}` — delete an existing patient

The application automatically validates create and update requests and returns `400` or `404` responses for invalid IDs, fields, or operations.

## Patient model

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

## Project files

- `main.py` — FastAPI application and routes
- `patients.json` — fictional sample records used by the API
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
