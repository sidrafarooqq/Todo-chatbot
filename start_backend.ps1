$env:PYTHONPATH = "."
Write-Host "Starting Backend..." -ForegroundColor Cyan
Set-Location backend
..\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
