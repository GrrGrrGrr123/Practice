extern "C" {
    // Функция принимает сумму, курс исходной валюты к RUB и курс целевой валюты к RUB
    double convert_currency(double amount, double rate_from, double rate_to) {
        if (rate_to == 0.0) {
            return 0.0; // Защита от деления на ноль
        }
        // Переводим в базовую валюту (RUB), затем в целевую
        double in_rub = amount * rate_from;
        return in_rub / rate_to;
    }
}
