import unittest
from unittest.mock import patch, MagicMock
import requests
import main

class TestPythonWhiteBox(unittest.TestCase):
    """Тестирование методом белого ящика для main.py (100% покрытие веток)"""

    # --- 1. Тестирование функции get_all_rates() ---

    @patch("main.requests.get")
    def test_get_rates_filtering_and_math(self, mock_get):
        """Проверка ветки (if rate > 0) и инверсии курсов"""
        mock_resp = MagicMock()
        mock_resp.json.return_value = {
            "rates": {
                "USD": 1.0,
                "EUR": 0.8,
                "ZERO_VAL": 0.0,    # Должно отсеяться веткой if rate > 0
                "NEG_VAL": -10.0    # Должно отсеяться веткой if rate > 0
            }
        }
        mock_get.return_value = mock_resp

        rates = main.get_all_rates()
        self.assertEqual(len(rates), 2)
        self.assertAlmostEqual(rates["EUR"], 1.25) # 1.0 / 0.8 = 1.25
        self.assertNotIn("ZERO_VAL", rates)
        self.assertNotIn("NEG_VAL", rates)

    @patch("main.requests.get")
    def test_get_rates_request_exception(self, mock_get):
        """Проверка ветки (except requests.RequestException)"""
        mock_get.side_effect = requests.RequestException("Ошибка сети")
        self.assertIsNone(main.get_all_rates())

    # --- 2. Тестирование главной функции main() ---

    @patch("main.get_all_rates")
    @patch("builtins.print")
    def test_main_early_exit_on_api_fail(self, mock_print, mock_rates):
        """Проверка ветки (if not rates: return)"""
        mock_rates.return_value = None
        main.main()
        # Программа должна завершиться сразу, не запрашивая input()
        mock_print.assert_called_once_with("Загрузка курсов всех мировых валют...")

    @patch("main.get_all_rates")
    @patch("builtins.input")
    @patch("builtins.print")
    def test_main_all_menu_branches(self, mock_print, mock_input, mock_rates):
        """Проверка всех веток цикла while True: LIST, ошибки ввода, расчет, EXIT"""
        mock_rates.return_value = {"USD": 1.0, "RUB": 0.01}

        mock_input.side_effect = [
            "LIST",                 # Ветка 1: вывод списка валют
            "BAD1",                 # Ветка 2: неверная исходная валюта
            "USD", "BAD2",          # Ветка 3: неверная целевая валюта
            "USD", "RUB", "не_число", # Ветка 4: исключение ValueError при вводе суммы
            "USD", "RUB", "50,5",   # Ветка 5: успешный вызов C++ и замена запятой
            "EXIT"                  # Ветка 6: выход из цикла (break)
        ]

        main.main()

        output = "\n".join(str(c.args[0]) for c in mock_print.call_args_list if c.args)
        self.assertIn("Неизвестный код валюты", output)
        self.assertIn("Введите корректное число", output)
        self.assertIn("50.50 USD = 5,050.00 RUB", output)

if __name__ == "__main__":
    unittest.main(verbosity=2)
