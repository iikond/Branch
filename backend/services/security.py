
import secrets
import hashlib
import time

from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

SESSION_DURATION = 60 * 60 * 24 * 7  # 7 дней


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def create_session(conn, user_id: int) -> str:
    token = secrets.token_urlsafe(32)
    token_hash = hash_token(token)

    expires_at = int(time.time()) + SESSION_DURATION

    conn.execute(
        """
        INSERT INTO sessions (token_hash, user_id, expires_at)
        VALUES (?, ?, ?)
        """,
        (token_hash, user_id, expires_at)
    )

    return token


def delete_session(conn, token: str):
    conn.execute(
        "DELETE FROM sessions WHERE token_hash = ?",
        (hash_token(token),)
    )
