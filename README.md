# Медицинский диагностический сайт

Веб-сайт для компании медицинской диагностики, разработанный на Django с использованием Bootstrap 5.

## Функциональные возможности

### Для пользователей:
- Просмотр информации о компании и услугах
- Запись на прием к врачу
- Личный кабинет с историей записей
- Просмотр результатов диагностики
- Обратная связь через контактную форму

### Для администраторов:
- Управление пользователями и их записями
- Управление услугами и ценами
- Управление контентом сайта
- Просмотр статистики и отчетов

## Установка и запуск

### Способ 1: Локальная установка (без Docker)

1. Клонируйте репозиторий:
```bash
  git clone https://github.com/Alexandr901/Medical_Site
```
```bash
  cd medical_site
```
2. Установка зависимостей
```bash
  pip install -r requirements.txt
```
3. Создайте файл .env на основе .env.example
```bash
  cp .env.example .env
# Отредактируйте .env файл
```
4. Настройте базу данных PostgreSQL
5. Примените миграции
```bash
  python manage.py migrate
```
6. Создайте суперпользователя
```bash
  python manage.py createsuperuser
```
7. Соберите статические файлы:
```bash
  python manage.py collectstatic
```
8. Запустите сервер разработки
```bash
  python manage.py runserver
```

### Способ 2: Запуск с помощью Docker
1. Клонируйте репозиторий:
```bash
  git clone https://github.com/Alexandr901/Medical_Site
```
```bash
  cd medical_site
```
2. Создайте файл .env
```bash
  cp .env.example .env
```
3. Запустите с помощью Docker Compose
```bash
  docker-compose up --build
```
4. Инициализируйте базу данных
```bash
  docker-compose exec web python manage.py migrate
```
```bash
  docker-compose exec web python init_db.py
```
5. Откройте в браузере:

Сайт: http://localhost

Админка: http://localhost/admin
