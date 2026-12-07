# Online Learning Platform

A lightweight Django starter project using Python, Django templates, HTML, CSS, and SQLite.
No Java or JavaScript is required.

## 1. Open this folder in VS Code
Open the `OnlineLearningPlatform` folder.

## 2. Create and activate a virtual environment (Windows PowerShell)
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```
If PowerShell blocks activation, use the environment's Python directly as shown below.

## 3. Install Django
```powershell
python -m pip install -r requirements.txt
```
Or without activating:
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 4. Create database tables
```powershell
python manage.py migrate
```
Without activation:
```powershell
.\.venv\Scripts\python.exe manage.py migrate
```

## 5. Create an admin account
```powershell
python manage.py createsuperuser
```

## 6. Run the website
```powershell
python manage.py runserver
```
Open http://127.0.0.1:8000/

## 7. Admin panel
Open http://127.0.0.1:8000/admin/ and sign in with your superuser account.

## Video files
Teachers/admins can add lesson video files and PDF notes through Django admin.
Uploaded files are stored in the `media/` folder during development. A lesson page provides
an HTML video player and a download link. Students must download the file while online
to watch it later offline.

## Current starter features
- Homepage
- Course and lesson database models
- Video and PDF file fields
- Admin registration for courses and lessons

Next development steps: add student/teacher roles, enrollment, quizzes, and progress tracking.
