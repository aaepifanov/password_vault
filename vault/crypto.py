"""Хеширование и проверка мастер-пароля (учебная реализация)."""
import hashlib


def hash_password(password: str, salt: bytes) -> str:
    """Возвращает hex-хеш пароля с солью (PBKDF2-HMAC-SHA256).

    Args:
        password: Пароль в открытом виде.
        salt: Случайная соль (16+ байт).

    Returns:
        Hex-строка хеша.

    Raises:
        ValueError: Если соль короче 16 байт.
    """
    if len(salt) < 16:
        raise ValueError("Соль должна быть не короче 16 байт")
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, 100_000
    ).hex()


def verify_password(password: str, salt: bytes, expected_hash: str) -> bool:
    """Проверяет пароль против сохранённого хеша.

    Args:
        password: Введённый пароль.
        salt: Соль, использованная при хешировании.
        expected_hash: Сохранённый hex-хеш.

    Returns:
        True, если пароль верный, иначе False.
    """
    return hash_password(password, salt) == expected_hash