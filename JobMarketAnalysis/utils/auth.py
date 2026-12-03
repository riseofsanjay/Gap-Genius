"""
Local authentication — stores user accounts in users.json.
Passwords are SHA-256 hashed (never stored as plain text).
"""

import json
import hashlib
import os
import streamlit as st

USERS_FILE = os.path.join(os.path.dirname(__file__), "..", "users.json")


def _hash(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def _load() -> dict:
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    return {}


def _save(db: dict):
    with open(USERS_FILE, "w") as f:
        json.dump(db, f, indent=2)


def signup(name: str, email: str, password: str, current_role: str,
           target_role: str, experience: str, field: str = "") -> tuple[bool, str]:
    db = _load()
    email = email.lower().strip()
    if email in db:
        return False, "An account with this email already exists."
    db[email] = {
        "name": name,
        "email": email,
        "password_hash": _hash(password),
        "current_role": current_role,
        "target_role": target_role,
        "field": field,
        "experience": experience,
        "auth_provider": "email",
        "history": [],
    }
    _save(db)
    return True, "Account created successfully!"


def login(email: str, password: str) -> tuple[bool, dict | None, str]:
    db = _load()
    email = email.lower().strip()
    if email not in db:
        return False, None, "No account found with that email."
    if db[email]["password_hash"] != _hash(password):
        return False, None, "Incorrect password."
    user = dict(db[email])
    user.pop("password_hash", None)
    return True, user, "Welcome back!"


def update_history(email: str, entry: dict):
    db = _load()
    email = email.lower().strip()
    if email in db:
        db[email].setdefault("history", []).append(entry)
        if len(db[email]["history"]) > 10:
            db[email]["history"] = db[email]["history"][-10:]
        _save(db)


def require_login():
    """Call at the top of every page. Redirects if not logged in."""
    if "user" not in st.session_state or st.session_state.user is None:
        st.warning("Please log in first.")
        st.page_link("app.py", label="Go to Login", icon="🔐")
        st.stop()
    return st.session_state.user
