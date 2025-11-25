# Drive2 Scraper

[English version below / Версия на английском ниже]

---

# 🇷🇺 Drive2 Scraper (Russian)

Это Django-проект для автоматизированного сбора (парсинга) заголовков и ссылок на посты с сайта **drive2.com**. Скрипт сохраняет данные в базу данных PostgreSQL, исключая дубликаты.

## Функциональность

1.  **Сбор постов**: Проход по страницам категории (по умолчанию Audi A6) и сохранение новых постов.
2.  **Защита от дублей**: Уникальность проверяется по URL поста.
3.  **Админка Django**: Просмотр собранных данных через веб-интерфейс.

## Предварительные требования

*   Python 3.8+
*   PostgreSQL

## Установка

1.  **Клонируйте репозиторий:**
    ```bash
    git clone <ваша-ссылка-на-репозиторий>
    cd <папка-проекта>
    ```

2.  **Создайте виртуальное окружение и активируйте его:**
    ```bash
    python -m venv venv
    # Для Windows:
    venv\Scripts\activate
    # Для Linux/macOS:
    source venv/bin/activate
    ```

3.  **Установите зависимости:**
    ```bash
    pip install django psycopg2-binary requests beautifulsoup4
    ```

4.  **Настройка базы данных:**
    В файле `drive2/settings.py` прописаны следующие настройки БД:
    *   Имя БД: `drive2_db`
    *   Пользователь: `drive2_user`
    *   Пароль: `111`
    
    Создайте базу данных и пользователя в PostgreSQL:

    ```sql
    CREATE DATABASE drive2_db;
    CREATE USER drive2_user WITH PASSWORD '111';
    GRANT ALL PRIVILEGES ON DATABASE drive2_db TO drive2_user;
    -- Для Postgres 15+ может потребоваться:
    GRANT ALL ON SCHEMA public TO drive2_user;
    ```

5.  **Примените миграции:**
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```

6.  **Создайте суперпользователя (для доступа в админку):**
    ```bash
    python manage.py createsuperuser
    ```

## Использование

### Запуск парсера
Скрипт начинает сбор с заданной стартовой страницы и переходит по пагинации.
```bash
python scrape_drive2.py
```

### Просмотр данных
Запустите веб-сервер Django:
```bash
python manage.py runserver
```
Перейдите по адресу `http://127.0.0.1:8000/admin/` для просмотра собранных постов.

---

# 🇬🇧 Drive2 Scraper (English)

This is a Django-based project designed to scrape post titles and URLs from **drive2.com**. It saves the data into a PostgreSQL database, ensuring no duplicates are stored.

## Features

1.  **Post Scraping**: Crawls category pages (default is Audi A6) and saves new posts.
2.  **Duplicate Protection**: checks for uniqueness based on the Post URL.
3.  **Django Admin**: View collected data via a web interface.

## Prerequisites

*   Python 3.8+
*   PostgreSQL

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-link>
    cd <project-folder>
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    # For Windows:
    venv\Scripts\activate
    # For Linux/macOS:
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install django psycopg2-binary requests beautifulsoup4
    ```

4.  **Database Setup:**
    The `drive2/settings.py` file expects the following credentials:
    *   DB Name: `drive2_db`
    *   User: `drive2_user`
    *   Password: `111`
    
    Create the database and user in PostgreSQL:

    ```sql
    CREATE DATABASE drive2_db;
    CREATE USER drive2_user WITH PASSWORD '111';
    GRANT ALL PRIVILEGES ON DATABASE drive2_db TO drive2_user;
    ```

5.  **Apply migrations:**
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```

6.  **Create a superuser (to access Django Admin):**
    ```bash
    python manage.py createsuperuser
    ```

## Usage

### Run Scraper
The script starts scraping from the configured start URL and follows pagination.
```bash
python scrape_drive2.py
```

### View Data
Start the Django web server:
```bash
python manage.py runserver
```
Navigate to `http://127.0.0.1:8000/admin/` to view the collected posts.
