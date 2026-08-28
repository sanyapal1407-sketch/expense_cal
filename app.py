"""
Expense Tracker — backend
A small Flask + SQLite REST API for tracking personal expenses.

Endpoints:
    GET    /                     -> serves the frontend
    GET    /api/categories       -> list of allowed categories
    GET    /api/expenses         -> list all expenses
    POST   /api/expenses         -> add an expense
    DELETE /api/expenses/<id>    -> remove an expense
    GET    /api/summary          -> total spent, count, per-category totals
"""

import sqlite3
from datetime import datetime, date
from pathlib import Path

from flask import Flask, jsonify, request, render_template

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "expenses.db"

app = Flask(__name__)

CATEGORIES = ["Food", "Transport", "Bills", "Shopping", "Health", "Entertainment", "Other"]


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description  TEXT NOT NULL,
            category     TEXT NOT NULL,
            amount       REAL NOT NULL,
            expense_date TEXT NOT NULL,
            created_at   TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html", categories=CATEGORIES)


@app.route("/api/categories", methods=["GET"])
def get_categories():
    return jsonify(CATEGORIES)


@app.route("/api/expenses", methods=["GET"])
def get_expenses():
    conn = get_db()
    rows = conn.execute(
        "SELECT * FROM expenses ORDER BY expense_date DESC, id DESC"
    ).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])


@app.route("/api/expenses", methods=["POST"])
def add_expense():
    data = request.get_json(force=True) or {}

    description = (data.get("description") or "").strip()
    category = (data.get("category") or "").strip()
    amount = data.get("amount")
    expense_date = (data.get("date") or "").strip() or date.today().isoformat()

    if not description:
        return jsonify({"error": "Description is required"}), 400
    if category not in CATEGORIES:
        return jsonify({"error": "Invalid category"}), 400
    try:
        amount = float(amount)
        if amount <= 0:
            raise ValueError
    except (TypeError, ValueError):
        return jsonify({"error": "Amount must be a positive number"}), 400

    conn = get_db()
    cursor = conn.execute(
        """
        INSERT INTO expenses (description, category, amount, expense_date, created_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (description, category, amount, expense_date, datetime.utcnow().isoformat()),
    )
    conn.commit()
    new_id = cursor.lastrowid
    row = conn.execute("SELECT * FROM expenses WHERE id = ?", (new_id,)).fetchone()
    conn.close()
    return jsonify(dict(row)), 201


@app.route("/api/expenses/<int:expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    conn = get_db()
    row = conn.execute("SELECT id FROM expenses WHERE id = ?", (expense_id,)).fetchone()
    if row is None:
        conn.close()
        return jsonify({"error": "Expense not found"}), 404
    conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Deleted"}), 200


@app.route("/api/summary", methods=["GET"])
def get_summary():
    conn = get_db()
    rows = conn.execute("SELECT category, amount FROM expenses").fetchall()
    conn.close()

    total = sum(r["amount"] for r in rows)
    by_category = {}
    for r in rows:
        by_category[r["category"]] = by_category.get(r["category"], 0) + r["amount"]

    top_category = max(by_category, key=by_category.get) if by_category else None

    return jsonify(
        {
            "total": round(total, 2),
            "count": len(rows),
            "by_category": {k: round(v, 2) for k, v in by_category.items()},
            "top_category": top_category,
        }
    )


if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)
