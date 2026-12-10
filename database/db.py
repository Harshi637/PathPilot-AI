
import json
import sqlite3
import uuid
import re
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).with_name("pathpilot.db")


# ==================================================
# DATABASE CONNECTION
# ==================================================

def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def _base_mode(value):
    value = str(value or "").strip().lower()

    if "interview" in value:
        return "interview"

    if "short" in value:
        return "short"

    return "mcq"


# ==================================================
# USERNAME HELPERS
# ==================================================

def _username_slug(value):
    value = str(value or "").strip().lower()
    value = re.sub(r"[^a-z0-9_]+", "", value.replace(" ", "_"))
    value = value.strip("_")

    return value or "student"


def _generate_unique_username(base, existing_usernames):
    base = _username_slug(base)
    username = base
    counter = 2

    existing = {
        str(item).lower()
        for item in existing_usernames
        if item
    }

    while username.lower() in existing:
        username = f"{base}{counter}"
        counter += 1

    return username


# ==================================================
# DATABASE INITIALIZATION AND SAFE MIGRATION
# ==================================================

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

        # Add username column to existing databases.
        columns = {
            row["name"]
            for row in conn.execute(
                "PRAGMA table_info(students)"
            ).fetchall()
        }

        if "username" not in columns:
            conn.execute("""
                ALTER TABLE students
                ADD COLUMN username TEXT
            """)

        # Existing assessment table.
        conn.execute("""
            CREATE TABLE IF NOT EXISTS assessments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL,
                date TEXT NOT NULL,
                mode TEXT NOT NULL,
                role TEXT NOT NULL,
                score REAL NOT NULL,
                weak_skills TEXT NOT NULL,
                FOREIGN KEY(student_id) REFERENCES students(student_id)
            )
        """)

        # Existing question history table.
        conn.execute("""
            CREATE TABLE IF NOT EXISTS question_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL,
                role TEXT NOT NULL,
                mode TEXT NOT NULL,
                question_id TEXT NOT NULL,
                question_text TEXT NOT NULL,
                source TEXT DEFAULT '',
                level INTEGER DEFAULT 0,
                attempted_at TEXT NOT NULL,
                UNIQUE(student_id, role, mode, question_id),
                FOREIGN KEY(student_id) REFERENCES students(student_id)
            )
        """)

        # Existing roadmap table.
        conn.execute("""
            CREATE TABLE IF NOT EXISTS career_roadmaps (
                student_id TEXT PRIMARY KEY,
                role TEXT NOT NULL,
                fingerprint TEXT NOT NULL,
                roadmap_json TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                FOREIGN KEY(student_id) REFERENCES students(student_id)
            )
        """)

        # --------------------------------------------------
        # Migrate existing profiles and assign usernames.
        # --------------------------------------------------

        rows = conn.execute("""
            SELECT student_id, name, profile_json, username
            FROM students
            ORDER BY updated_at ASC
        """).fetchall()

        used_usernames = set()

        for row in rows:

            username = row["username"]

            if not username:
                try:
                    profile = json.loads(row["profile_json"])
                except (TypeError, json.JSONDecodeError):
                    profile = {}

                existing_profile_username = profile.get("username")

                if (
                    existing_profile_username
                    and existing_profile_username.lower()
                    not in used_usernames
                ):
                    username = _username_slug(
                        existing_profile_username
                    )
                else:
                    username = _generate_unique_username(
                        row["name"],
                        used_usernames,
                    )

            # Protect against any existing duplicate usernames.
            if username.lower() in used_usernames:
                username = _generate_unique_username(
                    username,
                    used_usernames,
                )

            used_usernames.add(username.lower())

            try:
                profile = json.loads(row["profile_json"])
            except (TypeError, json.JSONDecodeError):
                profile = {}

            profile["student_id"] = row["student_id"]
            profile["username"] = username

            conn.execute("""
                UPDATE students
                SET username=?, profile_json=?
                WHERE student_id=?
            """, (
                username,
                json.dumps(profile, ensure_ascii=False),
                row["student_id"],
            ))

        # Enforce case-insensitive uniqueness.
        conn.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS
            idx_students_username_unique
            ON students(username COLLATE NOCASE)
        """)


# ==================================================
# PROFILE MANAGEMENT
# ==================================================

def is_username_available(username, exclude_student_id=None):
    username = str(username or "").strip()

    if not username:
        return False

    with get_connection() as conn:

        if exclude_student_id:
            row = conn.execute("""
                SELECT student_id
                FROM students
                WHERE username=? COLLATE NOCASE
                AND student_id != ?
            """, (
                username,
                exclude_student_id,
            )).fetchone()

        else:
            row = conn.execute("""
                SELECT student_id
                FROM students
                WHERE username=? COLLATE NOCASE
            """, (username,)).fetchone()

    return row is None


def save_profile(profile):
    profile = dict(profile)

    student_id = str(
        profile.get("student_id") or ""
    ).strip()

    username = str(
        profile.get("username") or ""
    ).strip()

    if not username:
        # Temporary compatibility for existing app calls.
        # The updated profile form will require a username.
        username = _username_slug(profile.get("name"))

    if not re.fullmatch(r"[a-zA-Z0-9_]{3,30}", username):
        raise ValueError(
            "Username must contain 3-30 characters "
            "using only letters, numbers and underscores."
        )

    if not profile.get("name"):
        raise ValueError("Profile name is required.")

    # --------------------------------------------------
    # Generate a new ID only for a genuinely new profile.
    # --------------------------------------------------

    if not student_id:
        student_id = str(uuid.uuid4())

        if not is_username_available(username):
            raise ValueError(
                f"The username '{username}' is already taken."
            )

    else:
        # Verify the existing student exists.
        with get_connection() as conn:
            existing = conn.execute("""
                SELECT username
                FROM students
                WHERE student_id=?
            """, (student_id,)).fetchone()

        if not existing:
            raise ValueError(
                "The selected student profile does not exist."
            )

        # Preserve the old username if an older app operation
        # did not include the username field.
        if not profile.get("username"):
            username = existing["username"]

        if not is_username_available(
            username,
            exclude_student_id=student_id,
        ):
            raise ValueError(
                f"The username '{username}' is already taken."
            )

    profile["student_id"] = student_id
    profile["username"] = username

    with get_connection() as conn:
        conn.execute("""
            INSERT INTO students
            (student_id, name, profile_json, updated_at, username)
            VALUES (?, ?, ?, ?, ?)

            ON CONFLICT(student_id) DO UPDATE SET
                name=excluded.name,
                profile_json=excluded.profile_json,
                updated_at=excluded.updated_at,
                username=excluded.username
        """, (
            student_id,
            profile["name"],
            json.dumps(profile, ensure_ascii=False),
            datetime.now().isoformat(timespec="seconds"),
            username,
        ))

    return student_id


def get_profile(student_id):
    if not student_id:
        return None

    with get_connection() as conn:
        row = conn.execute("""
            SELECT profile_json
            FROM students
            WHERE student_id=?
        """, (student_id,)).fetchone()

    return json.loads(row["profile_json"]) if row else None


def get_profile_by_username_or_id(identifier):
    identifier = str(identifier or "").strip()

    if not identifier:
        return None

    with get_connection() as conn:
        row = conn.execute("""
            SELECT profile_json
            FROM students
            WHERE username=? COLLATE NOCASE
               OR student_id=?
            LIMIT 1
        """, (
            identifier,
            identifier,
        )).fetchone()

    return json.loads(row["profile_json"]) if row else None


def get_all_profiles():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT student_id, username, name, updated_at
            FROM students
            ORDER BY name COLLATE NOCASE ASC
        """).fetchall()

    return [dict(row) for row in rows]


def get_latest_profile():
    with get_connection() as conn:
        row = conn.execute("""
            SELECT profile_json
            FROM students
            ORDER BY updated_at DESC
            LIMIT 1
        """).fetchone()

    return json.loads(row["profile_json"]) if row else None


# ==================================================
# ASSESSMENT STORAGE
# ==================================================

def save_assessment(student_id, attempt, questions=None, level=0):
    if not student_id:
        return

    mode = str(attempt.get("mode", ""))

    history_mode = _base_mode(
        attempt.get("question_mode") or mode
    )

    role = str(attempt.get("role", ""))

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO assessments
            (student_id, date, mode, role, score, weak_skills)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            student_id,
            attempt["date"],
            mode,
            role,
            float(attempt["score"]),
            json.dumps(
                attempt.get("weak_skills", []),
                ensure_ascii=False,
            ),
        ))

        for question in questions or []:

            if not isinstance(question, dict):
                continue

            qid = str(question.get("id") or "").strip()
            qtext = str(question.get("question") or "").strip()

            if not qid or not qtext:
                continue

            conn.execute("""
                INSERT OR IGNORE INTO question_history
                (student_id, role, mode, question_id, question_text,
                 source, level, attempted_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                student_id,
                role,
                history_mode,
                qid,
                qtext,
                str(question.get("source", "")),
                int(level),
                datetime.now().isoformat(timespec="seconds"),
            ))


def get_assessments(student_id):
    if not student_id:
        return []

    with get_connection() as conn:
        rows = conn.execute("""
            SELECT date, mode, role, score, weak_skills
            FROM assessments
            WHERE student_id=?
            ORDER BY id ASC
        """, (student_id,)).fetchall()

    return [
        {
            "date": row["date"],
            "mode": row["mode"],
            "role": row["role"],
            "score": row["score"],
            "weak_skills": json.loads(row["weak_skills"]),
        }
        for row in rows
    ]


# ==================================================
# QUESTION HISTORY
# ==================================================

def get_seen_question_ids(student_id, role, mode):
    if not student_id:
        return set()

    with get_connection() as conn:
        rows = conn.execute("""
            SELECT question_id
            FROM question_history
            WHERE student_id=? AND role=? AND mode=?
        """, (
            student_id,
            role,
            _base_mode(mode),
        )).fetchall()

    return {row["question_id"] for row in rows}


def get_question_history(student_id, role=None, mode=None):
    if not student_id:
        return []

    query = """
        SELECT role, mode, question_id, question_text,
               source, level, attempted_at
        FROM question_history
        WHERE student_id=?
    """

    params = [student_id]

    if role:
        query += " AND role=?"
        params.append(role)

    if mode:
        query += " AND mode=?"
        params.append(_base_mode(mode))

    query += " ORDER BY id ASC"

    with get_connection() as conn:
        rows = conn.execute(query, params).fetchall()

    return [dict(row) for row in rows]


# ==================================================
# PERSONALIZED ROADMAP STORAGE
# ==================================================

def save_roadmap(student_id, role, fingerprint, roadmap):
    if not student_id:
        return

    with get_connection() as conn:
        conn.execute("""
            INSERT INTO career_roadmaps
            (student_id, role, fingerprint, roadmap_json, updated_at)
            VALUES (?, ?, ?, ?, ?)

            ON CONFLICT(student_id) DO UPDATE SET
                role=excluded.role,
                fingerprint=excluded.fingerprint,
                roadmap_json=excluded.roadmap_json,
                updated_at=excluded.updated_at
        """, (
            student_id,
            role,
            fingerprint,
            json.dumps(roadmap, ensure_ascii=False),
            datetime.now().isoformat(timespec="seconds"),
        ))


def get_roadmap(student_id, fingerprint=None):
    if not student_id:
        return None

    with get_connection() as conn:
        row = conn.execute("""
            SELECT role, fingerprint, roadmap_json, updated_at
            FROM career_roadmaps
            WHERE student_id=?
        """, (student_id,)).fetchone()

    if not row:
        return None

    if fingerprint and row["fingerprint"] != fingerprint:
        return None

    return {
        "role": row["role"],
        "fingerprint": row["fingerprint"],
        "roadmap": json.loads(row["roadmap_json"]),
        "updated_at": row["updated_at"],
    }


def update_roadmap_task(
    student_id,
    fingerprint,
    week_number,
    task_id,
    completed,
):
    if not student_id:
        return False

    with get_connection() as conn:

        row = conn.execute("""
            SELECT roadmap_json
            FROM career_roadmaps
            WHERE student_id=? AND fingerprint=?
        """, (
            student_id,
            fingerprint,
        )).fetchone()

        if not row:
            return False

        roadmap = json.loads(row["roadmap_json"])
        task_found = False

        for week in roadmap.get("weeks", []):

            if int(week.get("week", 0)) != int(week_number):
                continue

            for task in week.get("tasks", []):

                if str(task.get("id")) == str(task_id):
                    task["completed"] = bool(completed)
                    task_found = True
                    break

        if not task_found:
            return False

        conn.execute("""
            UPDATE career_roadmaps
            SET roadmap_json=?, updated_at=?
            WHERE student_id=? AND fingerprint=?
        """, (
            json.dumps(roadmap, ensure_ascii=False),
            datetime.now().isoformat(timespec="seconds"),
            student_id,
            fingerprint,
        ))

    return True
