"""Проверка расчёта для текста с HTML-разметкой и сравнениями Python."""

import unittest

from scripts.update_reading_times import reading_range


class ReadingTimesTest(unittest.TestCase):
    def test_comparisons_count_as_prose(self):
        comparisons = "`a < b` или `c > d` " * 40
        markdown = f"<span>{comparisons}</span>"

        self.assertEqual(reading_range(markdown), (2, 3))
