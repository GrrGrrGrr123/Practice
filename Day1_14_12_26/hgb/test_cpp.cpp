#include <cassert>
#include <cmath>
#include <iostream>

// Подключаем тестируемый файл напрямую
#include "converter.cpp"

// Вспомогательная функция для сравнения чисел с плавающей точкой
bool is_close(double a, double b, double eps = 1e-6) {
    return std::fabs(a - b) < eps;
}

int main() {
    std::cout << "[WHITE-BOX C++] Запуск тестов для converter.cpp...\n";

    // Тест 1: Ветка (if rate_to == 0.0) -> защита от деления на ноль
    assert(convert_currency(100.0, 1.0, 0.0) == 0.0);
    std::cout << "  [OK] Ветка 1: Защита от деления на ноль (rate_to == 0)\n";

    // Тест 2: Ветка (else) -> стандартный расчет (amount * rate_from) / rate_to
    assert(is_close(convert_currency(200.0, 0.5, 0.25), 400.0));
    std::cout << "  [OK] Ветка 2: Штатное вычисление кросс-курса\n";

    // Тест 3: Граничные значения (нулевая сумма и отрицательные числа)
    assert(convert_currency(0.0, 1.5, 0.5) == 0.0);
    assert(is_close(convert_currency(-50.0, 2.0, 1.0), -100.0));
    std::cout << "  [OK] Граничные значения (0 и отрицательные числа)\n";

    // Тест 4: Проверка отладочной функции (если она есть в файле)
    assert(is_close(convert_currency_debug(10.0, 1.0, 0.1), 100.0));
    std::cout << "  [OK] Отладочная функция convert_currency_debug\n";

    std::cout << "[WHITE-BOX C++] Все ветки converter.cpp успешно пройдены!\n\n";
    return 0;
}
