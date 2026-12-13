from datetime import datetime, timezone
from pathlib import Path
import sqlite3

from flask import Flask, jsonify, render_template, request

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "notes.db"

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        conn.commit()


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/notes")
def get_notes():
    with get_db() as conn:
        rows = conn.execute(
            "SELECT id, text, created_at FROM notes ORDER BY id DESC"
        ).fetchall()
    return jsonify([dict(row) for row in rows])


@app.post("/notes")
def create_note():
    data = request.get_json(silent=True) or {}
    note_text = data.get("text", "")
    if not isinstance(note_text, str) or not note_text.strip():
        return jsonify({"error": "Note cannot be empty."}), 400

    created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with get_db() as conn:
        cursor = conn.execute(
            "INSERT INTO notes (text, created_at) VALUES (?, ?)",
            (note_text.strip(), created_at),
        )
        conn.commit()
        note_id = cursor.lastrowid

    return jsonify({
        "id": note_id,
        "text": note_text.strip(),
        "created_at": created_at
    }), 201


@app.errorhandler(500)
def internal_error(_error):
    return jsonify({"error": "An unexpected server error occurred."}), 500


init_db()

if __name__ == "__main__":
    app.run(debug=True)
