# TraceNest — Module 1: Lost Item Reporting

Student: Priya  
Backend: Python / Django  
Frontend: HTML5, CSS3, JavaScript  
Database: MySQL 8.x

## Included functionality
- Authenticated users can submit a lost-item report.
- Captures item name, category, description, last-seen date, approximate location and distinguishing features.
- Optional photograph upload with file type and size validation.
- Generates a unique report reference.
- Users can view their own reports and update permitted fields while a report is active.
- Stores submission timestamp and status.

## 1. Requirements
Use Python 3.10+ (3.11/3.12 recommended), MySQL 8.x and pip.

```bash
python -m venv venv
```

Windows:
```bash
venv\Scripts\activate
```

macOS/Linux:
```bash
source venv/bin/activate
```

Install:
```bash
pip install -r requirements.txt
```

## 2. MySQL database
Create a database and user in MySQL:

```sql
CREATE DATABASE tracenest_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'root'@'localhost' IDENTIFIED BY 'priya!';
GRANT ALL PRIVILEGES ON tracenest_db.* TO 'root'@'localhost';
FLUSH PRIVILEGES;
```

Set environment variables before running (or edit `tracenest/settings.py` for a local student setup):

Windows PowerShell:
```powershell
$env:DB_NAME="tracenest_db"
$env:DB_USER="tracenest_user"
$env:DB_PASSWORD="ChangeThisPassword!"
$env:DB_HOST="127.0.0.1"
$env:DB_PORT="3306"
$env:DJANGO_SECRET_KEY="replace-with-a-long-random-secret"
```

## 3. Run the project
From the folder containing `manage.py`:

```bash
python manage.py makemigrations lostitems
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

Sign in at `/accounts/login/`. The Django admin is at `/admin/`. Add item categories through the admin panel before submitting reports.

## 4. Main URLs
- `/` — lost-item dashboard and user's reports
- `/lost-items/new/` — submit a lost-item report
- `/lost-items/<id>/` — view report
- `/lost-items/<id>/edit/` — edit own active report
- `/accounts/login/` — login
- `/accounts/logout/` — logout

## Notes
- Module 1 implements lost-item reporting only. Found-item reporting, matching, claims, handover, notifications and analytics are separate TraceNest modules.
- Authentication uses Django's built-in user model and login system.
- Uploaded images are stored under `media/lost_items/` during development.
- The development server is not intended for production deployment.
