from config import Config
from database_manager import DatabaseManager
import csv  # Добавляем этот импорт


def test_all_functions():
    print("🚀 Тестирование всех функций БД")
    print("=" * 50)

    # Подключаемся к БД
    db = DatabaseManager(
        dbname=Config.DB_NAME,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        host=Config.DB_HOST,
        port=Config.DB_PORT
    )

    try:
        1. Создание таблицы
        print("\n1. 📊 СОЗДАНИЕ ТАБЛИЦЫ")
        db.create_table("products", """
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            price DECIMAL(10,2),
            quantity INT
        """)

        2. Добавление данных
        print("\n2. 📥 ДОБАВЛЕНИЕ ДАННЫХ")
        products = [
            {"name": "Ноутбук", "price": 50000.00, "quantity": 5},
            {"name": "Мышь", "price": 1500.00, "quantity": 10},
            {"name": "Клавиатура", "price": 3000.00, "quantity": 8}
        ]

        for product in products:
            db.insert("products", product)

        # 3. Выборка данных
        print("\n3. 📤 ВЫБОРКА ДАННЫХ")
        all_products = db.select("products")
        print("Все товары:")
        for product in all_products:
            print(f"  ID: {product[0]}, Название: {product[1]}, Цена: {product[2]}, Количество: {product[3]}")

        # 4. Выборка с условием
        print("\n4. 🔍 ВЫБОРКА С УСЛОВИЕМ")
        expensive_products = db.select("products", where="price > %s", params=(2000,))
        print("Товары дороже 2000 руб:")
        for product in expensive_products:
            print(f"  {product[1]} - {product[2]} руб")

        # 5. Обновление данных
        print("\n5. ✏️ ОБНОВЛЕНИЕ ДАННЫХ")
        db.update("products", {"price": 1400.00}, "name = %s", ("Мышь",))

        # Проверяем обновление
        updated = db.select("products", where="name = %s", params=("Мышь",))
        print("Обновленная мышь:")
        for product in updated:
            print(f"  {product[1]} - {product[2]} руб")

        # 6. Экспорт в CSV
        print("\n6. 💾 ЭКСПОРТ В CSV")
        db.export_to_csv("products", "products_export.csv")

        # 7. Удаление данных
        print("\n7. 🗑️ УДАЛЕНИЕ ДАННЫХ")
        db.delete("products", "name = %s", ("Клавиатура",))

        # Проверяем удаление
        remaining = db.select("products")
        print("Оставшиеся товары:")
        for product in remaining:
            print(f"  {product[1]}")

        # 8. Импорт из CSV (демонстрация)
        print("\n8. 📥 ИМПОРТ ИЗ CSV")
        # Сначала создадим тестовый CSV
        test_data = [
            ["name", "price", "quantity"],
            ["Монитор", "25000.00", "3"],
            ["Наушники", "5000.00", "7"]
        ]

        with open('test_import.csv', 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerows(test_data)

        db.import_from_csv("products", "test_import.csv")

        # Проверяем импорт
        all_after_import = db.select("products")
        print("Все товары после импорта:")
        for product in all_after_import:
            print(f"  {product[1]} - {product[2]} руб")

        print("\n🎉 Все функции протестированы успешно!")

    finally:
        # Закрываем подключение
        db.close()


if __name__ == "__main__":
    test_all_functions()