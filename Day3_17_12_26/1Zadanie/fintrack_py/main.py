from storage import MemoryStorage
from modules.validator import validate_transaction
from modules.analytics import calculate_totals, expenses_by_category
from modules.exporter import export_to_csv, export_to_json

def run():
    db = MemoryStorage()
    while True:
        print(
            "\n=== FinTrack ==="
        )
        print("1. Добавить операцию | 2. Список | 3. Аналитика | 4. Экспорт | 0. Выход")
        cmd = input("Выбор: ").strip()
        if cmd == "1":
            title = input("Название: ")
            try:
                amount = float(input("Сумма: "))
            except ValueError:
                print("Ошибка: сумма должна быть числом.")
                continue
            category = input("Категория: ")
            tx_type = input("Тип (income/expense): ")
            is_valid, message = validate_transaction(title, amount, category, tx_type)
            if not is_valid:
                print(message)
                continue
            db.add(title, amount, category, tx_type)
            print("Сохранено.")
        elif cmd == "2":
            for t in db.get_all():
                print(f"[{t.id}] {t.tx_type.upper()}: {t.title} — {t.amount:.2f} ({t.category})")
        elif cmd == "3":
            transactions = db.get_all()
            totals = calculate_totals(transactions)
            print(f"Доход: {totals['income']:.2f}")
            print(f"Расход: {totals['expense']:.2f}")
            print(f"Баланс: {totals['balance']:.2f}")
            for category, amount in expenses_by_category(transactions).items():
                print(f"{category}: {amount:.2f}")
        elif cmd == "4":
            filepath = input("Путь к файлу (например, report.json или report.csv): ").strip()
            if filepath.lower().endswith(".csv"):
                export_to_csv(db.get_all(), filepath)
            else:
                export_to_json(db.get_all(), filepath)
            print("Экспорт выполнен.")
        elif cmd == "0":
            break

if __name__ == "__main__":
    run()