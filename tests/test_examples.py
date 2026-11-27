"""Запуск примеров из глав с точной проверкой стандартного вывода."""

import re
import subprocess
import sys
import unittest
from pathlib import Path


DOCS = Path(__file__).resolve().parents[1] / "docs"
CASES = {
    "start": [
        [("3\n", "x = 10"), ("-2\n", "x = 0")],
        [("12\n3\n", "Условных секунд: 720"), ("12\n0\n", "Условных секунд: 0")],
        [("150\n6.5\n", "9.75"), ("0\n6.5\n", "0.00")],
    ],
    "division": [
        [("250\n", "2 50"), ("100\n", "1 0"), ("99\n", "0 99")],
        [("17\n", "2 3"), ("7\n", "1 0"), ("0\n", "0 0")],
        [("123321\n", "YES"), ("123456\n", "NO"), ("001010\n", "YES")],
    ],
    "conditions": [
        [("17\n", "Проверка завершена"), ("18\n", "Можно войти\nПроверка завершена")],
        [
            ("2000\n0\n1\n", "Бесплатная доставка\nБонус"),
            ("1499\n1\n0\n", "Бесплатная доставка"),
            ("1499\n0\n1\n", ""),
        ],
        [
            ("a\n", "Строчная английская буква"),
            ("Z\n", "Заглавная английская буква"),
            ("0\n", "Чётная цифра"),
            ("9\n", "Нечётная цифра"),
            ("!\n", "Специальный символ ASCII"),
            ("~\n", "Специальный символ ASCII"),
            ("ё\n", "Неизвестный символ"),
            (" \n", "Неизвестный символ"),
            ("\n", "Введи один символ"),
            ("ab\n", "Введи один символ"),
        ],
    ],
    "acmp": [
        [("2 3\n", "5"), ("1000000000 1000000000\n", "2000000000")],
        [("5 2 3\n", "60"), ("1 1 1\n", "2")],
        [("6 8 1\n", "7"), ("3 3 3\n", "0"), ("2 2 3\n", "1"), ("3 2 1\n", "2")],
        [("5\n", "5")],
        [("2 3 6\n", "YES"), ("2 3 5\n", "NO")],
    ],
    "ai": [
        [("2\n3\n", "23")],
        [("18\n", "Рано"), ("19\n", "Можно")],
    ],
}


class ExamplesTest(unittest.TestCase):
    def test_python_blocks(self):
        for chapter, case_groups in CASES.items():
            markdown = (DOCS / f"{chapter}.md").read_text(encoding="utf-8")
            examples = re.findall(r"^```python\n(.*?)^```$", markdown, re.M | re.S)
            with self.subTest(chapter=chapter):
                self.assertEqual(len(examples), len(case_groups))
            for index, (example, cases) in enumerate(zip(examples, case_groups), 1):
                for stdin, expected in cases:
                    with self.subTest(chapter=chapter, block=index, stdin=stdin):
                        result = subprocess.run(
                            [sys.executable, "-X", "utf8", "-c", example],
                            input=stdin,
                            encoding="utf-8",
                            capture_output=True,
                            timeout=5,
                        )
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(result.stdout, expected + "\n" if expected else "")
