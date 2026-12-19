"""Тесты для модуля vault.entries."""
import pytest

from vault.entries import (
    add_entry,
    delete_entry,
    get_entry,
    list_services,
    update_entry,
)
from vault.errors import (
    EmptyFieldError,
    EntryAlreadyExistsError,
    EntryNotFoundError,
)


def test_add_entry_ok():
    """Добавление записи работает."""
    vault = {}
    add_entry(vault, "github", "user", "pass")
    assert vault["github"] == {"login": "user", "password": "pass"}


def test_add_entry_duplicate_raises():
    """Дубликат сервиса → EntryAlreadyExistsError."""
    vault = {"github": {"login": "u", "password": "p"}}
    with pytest.raises(EntryAlreadyExistsError):
        add_entry(vault, "github", "u2", "p2")


def test_add_entry_empty_service_raises():
    """Пустое имя сервиса → EmptyFieldError."""
    vault = {}
    with pytest.raises(EmptyFieldError):
        add_entry(vault, "   ", "user", "pass")


def test_get_entry_ok():
    """Получение существующей записи."""
    vault = {"github": {"login": "u", "password": "p"}}
    assert get_entry(vault, "github") == {"login": "u", "password": "p"}


def test_get_entry_missing_raises():
    """Несуществующий сервис → EntryNotFoundError."""
    with pytest.raises(EntryNotFoundError):
        get_entry({}, "nope")


def test_list_services_sorted():
    """Список сервисов отсортирован."""
    vault = {
        "zeta": {"login": "u", "password": "p"},
        "alpha": {"login": "u", "password": "p"},
    }
    assert list_services(vault) == ["alpha", "zeta"]


def test_update_entry_login_only():
    """Обновление только логина."""
    vault = {"github": {"login": "old", "password": "p"}}
    update_entry(vault, "github", login="new")
    assert vault["github"]["login"] == "new"
    assert vault["github"]["password"] == "p"


def test_update_entry_missing_raises():
    """Обновление несуществующего сервиса → EntryNotFoundError."""
    with pytest.raises(EntryNotFoundError):
        update_entry({}, "nope", login="x")


def test_delete_entry_ok():
    """Удаление существующей записи."""
    vault = {"github": {"login": "u", "password": "p"}}
    delete_entry(vault, "github")
    assert "github" not in vault


def test_delete_entry_missing_raises():
    """Удаление несуществующего сервиса → EntryNotFoundError."""
    with pytest.raises(EntryNotFoundError):
        delete_entry({}, "nope")