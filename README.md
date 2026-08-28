# Ledger — Expense Tracker

A full-stack expense tracker built with a Flask + SQLite REST API on the backend
and a vanilla HTML/CSS/JavaScript dashboard on the frontend (no frontend
framework or build step required).

## Features

- Add, view, and delete expenses
- Categorize spending (Food, Transport, Bills, Shopping, Health,
  Entertainment, Other)
- Live dashboard: total spent, transaction count, top category
- Category breakdown shown as proportional bars
- Data persisted in a local SQLite database

## Tech stack

- **Backend:** Python, Flask, SQLite (via `sqlite3`)
- **Frontend:** HTML, CSS, vanilla JavaScript (`fetch` API)
- **No ORM, no build tools** — kept intentionally simple

## Project structure

```
expense-tracker/
├── app.py                 # Flask app + REST API
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Setup

1. Clone the repo and move into it:
   ```bash
   git clone https://github.com/<your-username>/expense-tracker.git
   cd expense-tracker
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Run the app:
   ```bash
   python app.py
   ```

4. Open **http://localhost:5000** in your browser.

The SQLite database (`expenses.db`) is created automatically on first run.

## API endpoints

| Method | Endpoint                | Description                    |
|--------|--------------------------|---------------------------------|
| GET    | `/api/expenses`         | List all expenses               |
| POST   | `/api/expenses`         | Add a new expense               |
| DELETE | `/api/expenses/<id>`    | Delete an expense                |
| GET    | `/api/summary`          | Total, count, and per-category totals |
| GET    | `/api/categories`       | List of allowed categories      |

## Possible next steps

- Add authentication so multiple users can track separately
- Filter/search expenses by date range or category
- Monthly comparison view
- Export to CSV
