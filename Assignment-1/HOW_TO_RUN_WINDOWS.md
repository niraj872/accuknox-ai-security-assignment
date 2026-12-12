# Run on Windows PowerShell

```powershell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Task 1:
```powershell
python task1_books_api_sqlite.py
```

Task 2 — start API in terminal 1:
```powershell
uvicorn sample_student_api:app --reload
```
Run client in terminal 2:
```powershell
python task2_student_scores_chart.py
```

Task 3:
```powershell
python task3_csv_sqlite.py
```

Offline tests:
```powershell
python -m unittest discover -s tests -v
```

Generated SQLite databases and chart are written to `outputs/`.
