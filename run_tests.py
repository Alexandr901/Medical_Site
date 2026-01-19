#!/usr/bin/env python
"""Запуск тестов через manage.py для правильной конфигурации Django"""

import os
import sys

import django


def run_tests():
    # Добавляем текущую директорию в путь Python
    project_root = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, project_root)

    # Настраиваем Django
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "medical_site.settings")

    try:
        django.setup()
    except Exception as e:
        print(f"Ошибка настройки Django: {e}")
        sys.exit(1)

    # Импортируем и запускаем тесты
    from django.core.management import execute_from_command_line

    # Запускаем тесты через manage.py
    execute_from_command_line(["manage.py", "test", "accounts"])


if __name__ == "__main__":
    run_tests()
