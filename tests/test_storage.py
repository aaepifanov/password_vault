"""Тесты для модуля vault.storage."""
import json

import pytest

from vault.errors import (
    CorruptedVaultError,
    VaultNotFoundError,
    WrongPasswordError,
)
from vault.storage import load_vault, save_vault, vault_exists


def test_save_and_load_roundtrip(tmp_path):
    """Сохранили и загрузили — получили те же данные."""
    path = tmp_path / "vault.json"
    data = {"github": {"login": "u", "password": "p"}}
    save_vault(path, data, "master")
    loaded = load_vault(path, "master")
    assert loaded == data


def test_load_wrong_password_raises(tmp_path):
    """Неверный мастер-пароль → WrongPasswordError."""
    path = tmp_path / "vault.json"
    save_vault(path, {"a": {"login": "u", "password": "p"}}, "master1")
    with pytest.raises(WrongPasswordError):
        load_vault(path, "master2")


def test_load_missing_file_raises(tmp_path):
    """Нет файла → VaultNotFoundError."""
    path = tmp_path / "missing.json"
    with pytest.raises(VaultNotFoundError):
        load_vault(path, "master")


def test_load_corrupted_file_raises(tmp_path):
    """Битый JSON → CorruptedVaultError."""
    path = tmp_path / "vault.json"
    path.write_text("{not valid json", encoding="utf-8")
    with pytest.raises(CorruptedVaultError):
        load_vault(path, "master")


def test_vault_exists(tmp_path):
    """vault_exists корректно проверяет наличие файла."""
    path = tmp_path / "vault.json"
    assert vault_exists(path) is False
    save_vault(path, {}, "master")
    assert vault_exists(path) is True


def test_saved_file_contains_hash_not_password(tmp_path):
    """В файле хранится хеш, а не сам мастер-пароль."""
    path = tmp_path / "vault.json"
    save_vault(path, {}, "master")
    raw = json.loads(path.read_text(encoding="utf-8"))
    assert "master_hash" in raw
    assert "salt" in raw
    assert raw["master_hash"] != "master"