import os

import django
from django.db import connection

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "medical_site.settings")
django.setup()

from django.contrib.auth import get_user_model

from main.models import HomePageContent, SiteSetting


def init_database():
    # Создаем суперпользователя
    User = get_user_model()
    if not User.objects.filter(username="admin").exists():
        User.objects.create_superuser(
            username="admin",
            email="admin@medical.ru",
            password="admin123",
            first_name="Администратор",
            last_name="Системы",
            phone_number="+7 (999) 999-99-99",
        )
        print("Суперпользователь создан")

    # Создаем настройки сайта
    if not SiteSetting.objects.exists():
        SiteSetting.objects.create(
            site_name="Медицинский Диагностический Центр",
            site_description="Профессиональная медицинская диагностика",
            phone_number="+7 (495) 123-45-67",
            email="info@medical-center.ru",
            address="г. Москва, ул. Медицинская, д. 1",
            working_hours="Пн-Пт: 8:00-20:00\nСб: 9:00-18:00\nВс: 10:00-16:00",
            facebook_url="https://facebook.com",
            instagram_url="https://instagram.com",
            twitter_url="https://twitter.com",
        )
        print("Настройки сайта созданы")

    # Создаем контент главной страницы
    if not HomePageContent.objects.exists():
        HomePageContent.objects.create(
            title="Профессиональная медицинская диагностика",
            subtitle="Точная диагностика - залог правильного лечения",
            about_title="О нашем медицинском центре",
            about_content="Мы - современный медицинский диагностический центр с многолетним опытом работы...",
            services_title="Наши услуги",
            services_description="Мы предлагаем полный спектр диагностических услуг...",
        )
        print("Контент главной страницы создан")

    print("Инициализация базы данных завершена")


if __name__ == "__main__":
    init_database()
