
import time

from fastapi import APIRouter, HTTPException, Response, Request, Depends
from fastapi import status

from backend.database.connection import get_db
from backend.schemas.auth import LoginRequest, RegisterRequest
from backend.services.security import (
    password_hash,
    create_session,
    delete_session,
    hash_token,
    SESSION_DURATION
)

router = APIRouter()

COOKIE_NAME = "branch_session"

# Для локальной разработки HTTP.
# На production с HTTPS обязательно поставить True.
COOKIE_SECURE = False


def get_current_user(request: Request):
    token = request.cookies.get(COOKIE_NAME)

    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Требуется авторизация"
        )

    with get_db() as conn:
        user = conn.execute(
            """
            SELECT users.id, users.username, users.display_name, users.email
            FROM sessions
            JOIN users ON users.id = sessions.user_id
            WHERE sessions.token_hash = ?
              AND sessions.expires_at > ?
            """,
            (hash_token(token), int(time.time()))
        ).fetchone()

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Сессия недействительна или истекла"
        )

    return dict(user)


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(user: RegisterRequest, response: Response):
    hashed_password = password_hash.hash(user.password)

    try:
        with get_db() as conn:
            cursor = conn.execute(
                """
                INSERT INTO users (
                    username,
                    display_name,
                    hashed_password,
                    email
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    user.username,
                    user.display_name,
                    hashed_password,
                    str(user.email)
                )
            )

            user_id = cursor.lastrowid
            token = create_session(conn, user_id)

    except Exception as error:
        import sqlite3

        if isinstance(error, sqlite3.IntegrityError):
            raise HTTPException(
                status_code=409,
                detail="Никнейм или email уже занят"
            )
        raise

    response.set_cookie(
        key=COOKIE_NAME,
        value=token,
        httponly=True,
        secure=COOKIE_SECURE,
        samesite="lax",
        max_age=SESSION_DURATION,
        path="/"
    )

    return {"message": "Аккаунт создан"}


@router.post("/login")
def login(user: LoginRequest, response: Response):
    with get_db() as conn:
        account = conn.execute(
            """
            SELECT id, username, hashed_password
            FROM users
            WHERE username = ?
            """,
            (user.username,)
        ).fetchone()

        if account is None or not password_hash.verify(
            user.password,
            account["hashed_password"]
        ):
            raise HTTPException(
                status_code=401,
                detail="Неверный никнейм или пароль"
            )

        token = create_session(conn, account["id"])

    response.set_cookie(
        key=COOKIE_NAME,
        value=token,
        httponly=True,
        secure=COOKIE_SECURE,
        samesite="lax",
        max_age=SESSION_DURATION,
        path="/"
    )

    return {"message": "Вход выполнен"}


@router.post("/logout")
def logout(request: Request, response: Response):
    token = request.cookies.get(COOKIE_NAME)

    if token:
        with get_db() as conn:
            delete_session(conn, token)

    response.delete_cookie(
        key=COOKIE_NAME,
        path="/",
        httponly=True,
        secure=COOKIE_SECURE,
        samesite="lax"
    )

    return {"message": "Выход выполнен"}


@router.get("/me")
def me(current_user: dict = Depends(get_current_user)):
    return current_user
