"""Тесты для модуля vault.crypto."""
import pytest

from vault.crypto import hash_password, verify_password


def test_hash_password_returns_hex():
    """Хеш — строка из hex-символов."""
    result = hash_password("secret", b"0" * 16)
    assert isinstance(result, str)
    assert len(result) == 64


def test_hash_password_different_salts():
    """С разными солями хеши разные."""
    h1 = hash_password("secret", b"0" * 16)
    h2 = hash_password("secret", b"1" * 16)
    assert h1 != h2


def test_hash_password_short_salt_raises():
    """Соль короче 16 байт → ValueError."""
    with pytest.raises(ValueError):
        hash_password("secret", b"short")


def test_verify_password_ok():
    """Верный пароль проходит проверку."""
    salt = b"0" * 16
    h = hash_password("secret", salt)
    assert verify_password("secret", salt, h) is True


def test_verify_password_wrong():
    """Неверный пароль не проходит."""
    salt = b"0" * 16
    h = hash_password("secret", salt)
    assert verify_password("wrong", salt, h) is False