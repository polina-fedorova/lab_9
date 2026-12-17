# ЛР № 9. GitHub Actions

Пакет CI содержит тесты из ЛР № 3, 4 и 6. В корне репозитория должны присутствовать `requirements.txt`, `conftest.py`, каталоги тестов, `_shared` и `.github/workflows/run-tests.yml`.

Локальный прогон из корня проекта: `python -m pip install -r requirements.txt`, затем `python -m pytest -v lab06_unit` и `python -m pytest -v lab03_login lab04_contact`.

Первый коммит в публичном репозитории запускает workflow **Run QA tests**. Откройте **Actions → Run QA tests**, выберите запуск с нужным коммитом и откройте задачу **pytest**. Сценарий предусматривает 20 модульных проверок и 3 UI-теста.
