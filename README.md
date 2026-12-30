# Student Portal — Django Version

This project converts the original responsive Bootstrap 5 Student Portal into a Django application. The existing page markup, Bootstrap CDN, custom CSS, and browser-side demo form validation are retained.

## Pages and URLs

| Page | URL |
|---|---|
| Home | `/` |
| About | `/about/` |
| Add Student | `/add-student/` |
| Courses | `/courses/` |
| Contact | `/contact/` |

## Run on Windows (PowerShell)

**1. Open the project folder**

```powershell
cd student_portal_django
```

**2. Create a virtual environment**

```powershell
py -m venv venv
```

**3. Activate the virtual environment**

```powershell
.\venv\Scripts\Activate.ps1
```

**4. Install dependencies**

```powershell
pip install -m django
```

**5. Start the Django development server**

```powershell
python manage.py runserver
```

**7. Open the project in your browser**

http://127.0.0.1:8000/

### Troubleshooting

- If `py` is not recognized, try using `python` instead.
- If PowerShell blocks virtual environment activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the virtual environment again.

## Django Project Structure

The request flow is:

```text
Browser URL
    ↓
studentportal/urls.py
    ↓
Matching function in portal/views.py
    ↓
HTML file in portal/templates/portal/
    ↓
Browser
```

CSS and JavaScript are served from `portal/static/portal/` using Django's `{% static %}` template tag.

## Forms and Functionality

The original README states that the forms perform browser-side validation only and do not save data or send messages to a server.

This behavior is intentionally preserved. The Django integration does not add database storage or email functionality.

---

**Project:** `student-portal-django`
