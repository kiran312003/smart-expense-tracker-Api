# Smart Expense Tracker API

A lightweight RESTful API built with Python and FastAPI for personal expense management. It supports creating expenses, listing them, filtering by category, calculating totals, and deleting expenses.

## Requirements
- Python 3.9 or higher

## Installation
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

On Windows PowerShell, use:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Running the Server
```bash
uvicorn src.main:app --reload
```

The API will be available at http://127.0.0.1:8001/docs.

## Running Tests
```bash
pytest
```
