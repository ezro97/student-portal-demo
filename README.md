# Student Portal

A small Flask web app used to demonstrate a DevSecOps pipeline. All student records are made-up sample data.

## Run locally
    pip install -r requirements.txt
    python portal.py

The database is created automatically on the first run (or run `python setup_db.py` to reset it).
Open http://127.0.0.1:5000

## Pages
- `/` search form
- `/student?roll=23P-0001` search result
- `/students` list of all students
- `/admin` JSON summary, needs the `X-Admin-Token` header and the `ADMIN_TOKEN` environment variable

## Security pipeline
`.github/workflows/secure-delivery.yml` runs on every push: Gitleaks (secrets), Semgrep (SAST), Trivy (vulnerable libraries), then a Security Gate that runs only if all three pass.
