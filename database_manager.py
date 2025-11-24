import pymysql
import csv
from typing import List, Tuple, Optional


class DatabaseManager:
    def __init__(self, dbname: str, user: str, password: str, host: str, port: int = 3306):
        self.connection_params = {
            'database': dbname,
            'user': user,
            'password': password,
            'host': host,
            'port': port,
            'charset': 'utf8mb4'
        }
        self.connection = None
        self.connect()

    def connect(self):
        """Подключение к MySQL базе данных"""
        try:
            self.connection = pymysql.connect(**self.connection_params)
            print("✅ Успешное подключение к MySQL БД")
        except Exception as e:
            print(f"❌ Ошибка подключения: {e}")
            raise

    def execute_query(self, query: str, params: Tuple = None, fetch: bool = False):
        """Выполнение SQL запроса"""
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(query, params)
                if fetch:
                    return cursor.fetchall()
                self.connection.commit()
                return True
        except Exception as e:
            print(f"❌ Ошибка запроса: {e}")
            self.connection.rollback()
            return False

    def create_table(self, table_name: str, columns: str):
        """Создание таблицы"""
        query = f"CREATE TABLE IF NOT EXISTS {table_name} ({columns})"
        success = self.execute_query(query)
        if success:
            print(f"✅ Таблица '{table_name}' создана")
        return success

    def drop_table(self, table_name: str):
        """Удаление таблицы"""
        query = f"DROP TABLE IF EXISTS {table_name}"
        success = self.execute_query(query)
        if success:
            print(f"✅ Таблица '{table_name}' удалена")
        return success

    def insert(self, table_name: str, data: dict):
        """Добавление данных"""
        columns = ', '.join(data.keys())
        placeholders = ', '.join(['%s'] * len(data))
        values = tuple(data.values())

        query = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
        success = self.execute_query(query, values)
        if success:
            print(f"✅ Данные добавлены в '{table_name}'")
        return success

    def select(self, table_name: str, columns: str = "*", where: str = None, params: Tuple = None):
        """Выборка данных"""
        query = f"SELECT {columns} FROM {table_name}"
        if where:
            query += f" WHERE {where}"

        result = self.execute_query(query, params, fetch=True)
        return result

    def update(self, table_name: str, updates: dict, where: str, where_params: Tuple = None):
        """Обновление данных"""
        set_clause = ', '.join([f"{key} = %s" for key in updates.keys()])
        values = tuple(updates.values())

        if where_params:
            values += where_params

        query = f"UPDATE {table_name} SET {set_clause} WHERE {where}"
        success = self.execute_query(query, values)
        if success:
            print(f"✅ Данные в '{table_name}' обновлены")
        return success

    def delete(self, table_name: str, where: str, params: Tuple = None):
        """Удаление данных"""
        query = f"DELETE FROM {table_name} WHERE {where}"
        success = self.execute_query(query, params)
        if success:
            print(f"✅ Данные из '{table_name}' удалены")
        return success

    def export_to_csv(self, table_name: str, filename: str):
        """Экспорт таблицы в CSV"""
        try:
            # Получаем данные
            data = self.select(table_name)
            if not data:
                print("❌ Нет данных для экспорта")
                return False

            # Получаем названия колонок
            with self.connection.cursor() as cursor:
                cursor.execute(f"SELECT * FROM {table_name} LIMIT 1")
                columns = [desc[0] for desc in cursor.description]

            # Записываем в CSV
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(columns)  # Заголовки
                writer.writerows(data)  # Данные

            print(f"✅ Данные экспортированы в '{filename}'")
            return True

        except Exception as e:
            print(f"❌ Ошибка экспорта: {e}")
            return False

    def import_from_csv(self, table_name: str, filename: str):
        """Импорт данных из CSV"""
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                reader = csv.reader(file)
                columns = next(reader)  # Первая строка - заголовки

                for row in reader:
                    data = dict(zip(columns, row))
                    self.insert(table_name, data)

            print(f"✅ Данные импортированы из '{filename}'")
            return True

        except Exception as e:
            print(f"❌ Ошибка импорта: {e}")
            return False

    def close(self):
        """Закрытие подключения"""
        if self.connection:
            self.connection.close()
            print("✅ Подключение закрыто")