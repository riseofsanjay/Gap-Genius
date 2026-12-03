"""
Google OAuth 2.0 login via streamlit-oauth.
Handles sign-in and auto-creates a local user record on first login.
"""

from __future__ import annotations
import streamlit as st
from utils.auth import _load, _save


# Google OAuth endpoints
_AUTHORIZE_URL    = "https://accounts.google.com/o/oauth2/v2/auth"
_TOKEN_URL        = "https://oauth2.googleapis.com/token"
_REFRESH_URL      = "https://oauth2.googleapis.com/token"
_REVOKE_URL       = "https://oauth2.googleapis.com/revoke"


def _get_credentials() -> tuple[str | None, str | None]:
    """Read Google Client ID / Secret from .streamlit/secrets.toml."""
    try:
        return st.secrets["GOOGLE_CLIENT_ID"], st.secrets["GOOGLE_CLIENT_SECRET"]
    except Exception:
        return None, None


def google_configured() -> bool:
    cid, csec = _get_credentials()
    return bool(cid and csec)


def render_google_button(redirect_uri: str = "http://localhost:8501", key: str = "google_oauth") -> dict | None:
    """
    Render the 'Continue with Google' button.
    Returns the OAuth result dict on success, None otherwise.
    """
    from streamlit_oauth import OAuth2Component

    client_id, client_secret = _get_credentials()
    if not client_id:
        return None

    oauth2 = OAuth2Component(
        client_id=client_id,
        client_secret=client_secret,
        authorize_endpoint=_AUTHORIZE_URL,
        token_endpoint=_TOKEN_URL,
        refresh_token_endpoint=_REFRESH_URL,
        revoke_token_endpoint=_REVOKE_URL,
    )

    return oauth2.authorize_button(
        name="  Continue with Google",
        redirect_uri=redirect_uri,
        scope="openid email profile",
        key=key,
        extras_params={"prompt": "select_account"},
        use_container_width=True,
        icon="https://www.gstatic.com/firebasejs/ui/2.0.0/images/auth/google.svg",
    )


def process_google_result(result: dict) -> dict | None:
    """
    Decode the Google id_token, create/fetch the local user record,
    and return the user dict (without password_hash).
    """
    if not result:
        return None

    try:
        import jwt as pyjwt
        token    = result.get("token", {})
        id_token = token.get("id_token")

        if not id_token:
            st.error("Google login did not return an id_token.")
            return None

        payload = pyjwt.decode(id_token, options={"verify_signature": False})
        email   = payload.get("email", "").lower().strip()
        name    = payload.get("name", email.split("@")[0])
        picture = payload.get("picture", "")

        if not email:
            st.error("Could not retrieve email from Google.")
            return None

        # Create the user if they don't exist yet
        db = _load()
        if email not in db:
            db[email] = {
                "name":          name,
                "email":         email,
                "password_hash": "",          # Google users have no local password
                "picture":       picture,
                "current_role":  "",
                "target_role":   "",
                "field":         "",
                "experience":    "",
                "history":       [],
                "auth_provider": "google",
                "needs_profile": True,        # flag: must complete profile on first login
            }
            _save(db)

        user = dict(db[email])
        user.pop("password_hash", None)
        return user

    except Exception as e:
        st.error(f"Google login failed: {e}")
        return None


def save_profile(email: str, field: str, target_role: str,
                 current_role: str, experience: str):
    """Persist profile updates and clear the needs_profile flag."""
    db = _load()
    email = email.lower().strip()
    if email in db:
        db[email].update({
            "field":         field,
            "target_role":   target_role,
            "current_role":  current_role,
            "experience":    experience,
            "needs_profile": False,
        })
        _save(db)
