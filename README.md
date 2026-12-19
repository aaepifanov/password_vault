# Password Vault (Учебный проект)

Консольное приложение на Python для хранения логинов и паролей.

## Возможности
- Добавление, просмотр, обновление и удаление записей.
- Защита мастер-паролем (PBKDF2-HMAC-SHA256 + соль).
- Хранение данных в JSON-файле.
- CLI на `argparse`.

## Запуск

```bash
pip install -r requirements.txt
python main.py --action add --service github --login my_user