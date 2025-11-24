# Database Manager for MySQL

Простой и удобный Python-скрипт для работы с базой данных MySQL.

## 📋 Возможности

- Подключение к MySQL базе данных
- Создание и удаление таблиц
- Добавление, чтение, обновление и удаление данных (CRUD)
- Экспорт данных в CSV файлы
- Импорт данных из CSV файлов

## 🚀 Быстрый старт

### Установка зависимостей

```bash
pip install pymysql python-dotenv

Настройка подключения

Создайте файл .env в корне проекта
Заполните его вашими данными:
env
DB_NAME=your_database_name
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=your_host.gino.ru
DB_PORT=3306
