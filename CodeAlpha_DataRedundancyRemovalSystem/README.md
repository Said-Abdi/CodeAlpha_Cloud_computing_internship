# Data Redundancy Removal System

A professional Flask web application that identifies duplicate records, detects possible false positives, and stores only unique verified data in a SQLite database.

This project was developed as part of the **CodeAlpha Cloud computing Internship**. It serves as a comprehensive demonstration of:
* **Backend Validation & Duplicate Detection** (Python)
* **Database Management** (SQLite)
* **Frontend Design** (Modern, responsive web interface)

Designed to demonstrate real-world Cloud Computing practices and suitable for professional portfolios and GitHub showcases.

## Features

- Modern Flask web application.
- Dark responsive SaaS-style dashboard.
- Add new records through a validated form.
- Detect exact duplicate records.
- Detect likely duplicate records using similarity scoring.
- Classify similar records as false positives.
- Prevent duplicate records from being inserted into the database.
- Display red alert for duplicate records.
- Display yellow warning for false positives.
- Display green success message for unique records.
- SQLite database support by default.
- Records list with search and pagination.
- View record details.
- Edit existing records.
- Delete records.
- Recent activity tracking.
- Bootstrap 5 user interface.
- Bootstrap Icons integration.
- Duplicate form submission protection.

## Database Architecture

The application currently uses SQLite for database management. The system architecture is designed to support migration to cloud-hosted databases such as PostgreSQL, AWS RDS, or Azure Database in future deployments.

## Technologies

- Python 3
- Flask
- SQLite
- Bootstrap 5
- Bootstrap Icons
- HTML, CSS, JavaScript

## Project Structure
```text
DataRedundancy/
|
├── app.py
├── routes.py
├── classifier.py
├── database.py
├── models.py
├── requirements.txt
|
├── data_redundancy/
│   ├── classifier.py
│   ├── database.py
│   └── models.py
|
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── add_record.html
│   ├── records.html
│   ├── result.html
│   └── about.html
|
├── static/
│   ├── css/style.css
│   └── js/script.js
|
└── README.md
```

## Installation

1. Create and activate a virtual environment.

```powershell
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies.

```powershell
pip install -r requirements.txt
```

3. Run the application.

```powershell
python app.py
```

4. Open the app in your browser.

```text
http://127.0.0.1:5000
```

## Screenshots

### Dashboard
![Dashboard](Screenshots/Dashboard.png)

### Add Record
![Add Record](Screenshots/add_record.png)

### Detection Result
![Detection result](Screenshots/detection_result.png)

### Records List
![Records](Screenshots/records_list.png)

### About
![About](Screenshots/about_project.png)

## How It Works

The Flask routes collect and validate user input, then pass each incoming record to the existing classifier. The classifier calculates fingerprints and similarity scores, classifies the data as `unique`, `redundant`, or ` false positive`, and the SQLite adapter stores only verified unique records.

## Future Improvements

- Add user authentication and role-based access.
- Export records and activity reports as CSV or PDF.
- Add charts for duplicate trends over time.
- Deploy to Render, Railway, or PythonAnywhere.
- Add automated browser tests for the full validation workflow.

## Author

Developed by Said Abdisalam Ali as part of the CodeAlpha Cloud Computing Internship.

## License

This project was developed for educational purposes as part of the CodeAlpha Cloud computing Internship.
