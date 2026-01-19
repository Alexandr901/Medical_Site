import time

from django.core.management.base import BaseCommand
from django.db import connections
from django.db.utils import OperationalError


class Command(BaseCommand):
    """Команда для ожидания готовности базы данных"""

    def handle(self, *args, **options):
        self.stdout.write("Ожидание базы данных...")
        db_conn = None
        attempts = 0

        while not db_conn and attempts < 30:
            try:
                db_conn = connections["default"]
                db_conn.cursor()
                self.stdout.write(self.style.SUCCESS("База данных доступна!"))
            except OperationalError:
                self.stdout.write("База данных не готова, ожидание 1 секунду...")
                time.sleep(1)
                attempts += 1

        if not db_conn:
            self.stdout.write(self.style.ERROR("Не удалось подключиться к базе данных"))
