
# Job Portal (Flask)

A minimal job portal demonstrating roles (Job Seeker, Employer, Admin), authentication, job posting, search with filters, and applications.

## Quickstart

```
python -m venv venv
# Windows PowerShell
venv\Scripts\Activate.ps1
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
set FLASK_APP=run.py  # macOS/Linux: export FLASK_APP=run.py
python run.py
```

Open http://127.0.0.1:5000/

### Default Admin
- Email: `admin@example.com`
- Password: `admin123`

## Features
- Register/Login with role selection
- Employers: post/delete jobs and manage them in a dashboard
- Job Seekers: browse/search jobs and apply
- Admin: view users and jobs, delete non-admin users
- SQLite database by default (`jobportal.sqlite3`)

## Project Structure
```
jobportal/
  app/
    __init__.py
    models.py
    forms.py
    routes.py
    auth.py
    employer.py
    admin.py
    templates/
      base.html, index.html, job_detail.html, login.html, register.html,
      dashboard.html, post_job.html, admin.html
    static/
      styles.css
  config.py
  requirements.txt
  run.py
  README.md
```

## Notes
- For PostgreSQL, set `DATABASE_URL=postgresql+psycopg://user:pass@host:5432/dbname`.
- This demo stores resumes as links (URL). Replace with file uploads if required.
- For deployment (Render/Railway), set `SECRET_KEY` and `DATABASE_URL` environment variables.
