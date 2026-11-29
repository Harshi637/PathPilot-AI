
import json
import sqlite3
import uuid
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).with_name("pathpilot.db")


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                profile_json TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS assessments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL,
                date TEXT NOT NULL,
                mode TEXT NOT NULL,
                role TEXT NOT NULL,
                score REAL NOT NULL,
                weak_skills TEXT NOT NULL,
                FOREIGN KEY(student_id)
                    REFERENCES students(student_id)
            )
        """)


def save_profile(profile):
    profile = dict(profile)

    student_id = profile.get("student_id")

    # This project currently maintains one active student profile.
    # Reuse the existing profile ID if the form did not provide one.
    if not student_id:
        with get_connection() as conn:
            row = conn.execute("""
                SELECT student_id
                FROM students
                ORDER BY updated_at DESC
                LIMIT 1
            """).fetchone()

        if row:
            student_id = row["student_id"]
        else:
            student_id = str(uuid.uuid4())

    profile["student_id"] = student_id

    with get_connection() as conn:
        conn.execute("""
            INSERT INTO students (
                student_id, name, profile_json, updated_at
            )
            VALUES (?, ?, ?, ?)
            ON CONFLICT(student_id) DO UPDATE SET
                name = excluded.name,
                profile_json = excluded.profile_json,
                updated_at = excluded.updated_at
        """, (
            student_id,
            profile["name"],
            json.dumps(profile, ensure_ascii=False),
            datetime.now().isoformat(timespec="seconds")
        ))

    return student_id


def get_profile(student_id):
    with get_connection() as conn:
        row = conn.execute("""
            SELECT profile_json
            FROM students
            WHERE student_id = ?
        """, (student_id,)).fetchone()

    return json.loads(row["profile_json"]) if row else None


def get_latest_profile():
    with get_connection() as conn:
        row = conn.execute("""
            SELECT profile_json
            FROM students
            ORDER BY updated_at DESC
            LIMIT 1
        """).fetchone()

    return json.loads(row["profile_json"]) if row else None


def save_assessment(student_id, attempt):
    if not student_id:
        return

    with get_connection() as conn:
        conn.execute("""
            INSERT INTO assessments (
                student_id, date, mode, role, score, weak_skills
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            student_id,
            attempt["date"],
            attempt["mode"],
            attempt["role"],
            float(attempt["score"]),
            json.dumps(
                attempt.get("weak_skills", []),
                ensure_ascii=False
            )
        ))


def get_assessments(student_id):
    if not student_id:
        return []

    with get_connection() as conn:
        rows = conn.execute("""
            SELECT date, mode, role, score, weak_skills
            FROM assessments
            WHERE student_id = ?
            ORDER BY id ASC
        """, (student_id,)).fetchall()

    return [
        {
            "date": row["date"],
            "mode": row["mode"],
            "role": row["role"],
            "score": row["score"],
            "weak_skills": json.loads(row["weak_skills"])
        }
        for row in rows
    ]
