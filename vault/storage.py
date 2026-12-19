"""Загрузка и сохранение хранилища на диск с проверкой мастер-пароля."""
import json
import secrets
from pathlib import Path

from vault.crypto import hash_password, verify_password
from vault.errors import (
    CorruptedVaultError,
    VaultNotFoundError,
    WrongPasswordError,
)


def vault_exists(path: Path) -> bool:
    """Проверяет, существует ли файл хранилища.

    Args:
        path: Путь к файлу.

    Returns:
        True, если файл существует и не пуст.
    """
    return path.is_file() and path.stat().st_size > 0


def load_vault(path: Path, master_password: str) -> dict:
    """Загружает хранилище и проверяет мастер-пароль.

    Args:
        path: Путь к файлу хранилища.
        master_password: Мастер-пароль.

    Returns:
        Словарь записей.

    Raises:
        VaultNotFoundError: Если файла нет.
        CorruptedVaultError: Если файл повреждён.
        WrongPasswordError: Если мастер-пароль неверный.
    """
    if not vault_exists(path):
        raise VaultNotFoundError(f"Хранилище не найдено: {path}")

    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise CorruptedVaultError(f"Файл повреждён: {path}") from exc

    salt = bytes.fromhex(raw["salt"])
    if not verify_password(master_password, salt, raw["master_hash"]):
        raise WrongPasswordError("Неверный мастер-пароль")

    return raw["entries"]


def save_vault(path: Path, data: dict, master_password: str) -> None:
    """Атомарно сохраняет хранилище.

    Args:
        path: Путь к файлу.
        data: Словарь записей.
        master_password: Мастер-пароль.
    """
    if vault_exists(path):
        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
            salt = bytes.fromhex(raw["salt"])
        except (json.JSONDecodeError, KeyError):
            salt = secrets.token_bytes(16)
    else:
        salt = secrets.token_bytes(16)

    payload = {
        "salt": salt.hex(),
        "master_hash": hash_password(master_password, salt),
        "entries": data,
    }

    text = json.dumps(payload, ensure_ascii=False, indent=2)
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    tmp_path.write_text(text, encoding="utf-8")
    tmp_path.replace(path)