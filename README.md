# FastAPI Learning

A small FastAPI patient-management API for learning route handlers, path parameters, query parameters, and automatic API documentation. The records in `patients.json` are fictional sample data.

## Run locally

From the project directory in PowerShell:

```powershell
py -m venv .venv .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` to try the endpoints.

## Endpoints

- `GET /` — welcome message
- `GET /about` — API description
- `GET /view` — list all patient records
- `GET /view/{patient_id}` — get one record
- `GET /sort?sort_by=height&order=asc` — sort records by height, weight, or BMI

## Project files

- `main.py` — FastAPI application and routes
- `patients.json` — fictional sample records used by the API
- `requirements.txt` — Python dependencies

Virtual environments, Python cache files, local environment variables, and local modernization tooling are excluded from Git.
