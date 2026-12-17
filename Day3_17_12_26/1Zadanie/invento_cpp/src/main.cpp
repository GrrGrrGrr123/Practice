#include <iostream>
#include "Inventory.h"
#include "SearchModule.h"
#include "AuditModule.h"
#include "FileModule.h"

int main() {
    Inventory inv;
    inv.addDevice("Ноутбук Lenovo", "Бухгалтерия", 4, true);
    inv.addDevice("Принтер HP", "Отдел кадров", 7, false);

    int choice = -1;
    while (choice != 0) {
        std::cout << "=== InventoCPP ===\n"
                  << "1. Показать все | 2. Поиск | 3. Аудит износа | 4. Сохранить в файл | 0. Выход\n"
                  << "Выбор: ";
        std::cin >> choice;
        if (choice == 1) {
            for (const auto& d : inv.getAll()) {
                std::cout << "[" << d.id << "] " << d.name << " | " << d.department
                          << " | Лет: " << d.yearsInUse << " | Исправен: " << (d.isWorking ? "Да" : "Нет") << "\n";
            }
        } else if (choice == 2) {
            std::string dept;
            std::cout << "Введите отдел: ";
            std::cin >> dept;
            auto res = SearchModule::findByDepartment(inv.getAll(), dept);
            for (const auto& d : res) {
                std::cout << "[" << d.id << "] " << d.name << "\n";
            }
            auto broken = SearchModule::getBrokenDevices(inv.getAll());
            std::cout << "Неисправных устройств: " << broken.size() << "\n";
        } else if (choice == 3) {
            int count = AuditModule::countForWriteOff(inv.getAll());
            std::cout << "Подлежит списанию: " << count << "\n";
        } else if (choice == 4) {
            if (FileModule::saveToFile(inv.getAll(), "devices.txt")) {
                std::cout << "Сохранено.\n";
            } else {
                std::cout << "Ошибка сохранения.\n";
            }
        }
    }
    return 0;
}