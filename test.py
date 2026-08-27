
import unittest

import pandas as pd

from crime import (
    CrimeAnalyzer,
    compute_active_population,
    day_night_split,
    get_day_hours,
    get_night_hours,
    to_percentage,
    victimization_rate,
)


class TestFunctions(unittest.TestCase):

    def test_get_day_hours(self):
        self.assertEqual(get_day_hours(), list(range(6, 21)))

    def test_get_night_hours(self):
        expected = list(range(0, 6)) + list(range(21, 24))
        self.assertEqual(get_night_hours(), expected)

    def test_compute_active_population(self):
        day_active, night_active = compute_active_population(3000)
        self.assertEqual(day_active, 2250)
        self.assertEqual(night_active, 750)

    def test_to_percentage(self):
        counts = pd.Series([1, 1, 2])
        result = to_percentage(counts, 4)
        self.assertEqual(list(result), [25.0, 25.0, 50.0])

    def test_to_percentage_zero_total_raises_error(self):
        counts = pd.Series([1, 2, 3])
        with self.assertRaises(ValueError):
            to_percentage(counts, 0)

    def test_victimization_rate(self):
        result = victimization_rate(50, 1000)
        self.assertEqual(result, 5.0)

    def test_day_night_split(self):
        # denní hodiny: 8, 9, 14 -> 3 záznamy; noční: 22, 23, 2 -> 3 záznamy
        df = pd.DataFrame({"Hour": [8, 9, 22, 23, 2, 14]})
        day_count, night_count = day_night_split(df)
        self.assertEqual(day_count, 3)
        self.assertEqual(night_count, 3)


class TestCrimeAnalyzer(unittest.TestCase):

    def test_load_data_missing_file_raises_error(self):
        analyzer = CrimeAnalyzer("neexistujici_soubor.csv")
        with self.assertRaises(FileNotFoundError):
            analyzer.load_data()

    def test_load_data_creates_expected_columns(self):

        test_df = pd.DataFrame({
            "Primary Type": ["THEFT"],
            "Location Description": ["STREET"],
            "Date": ["01/15/2020 08:30:00 AM"],
        })
        test_df.to_csv("test_data.csv", index=False)

        analyzer = CrimeAnalyzer("test_data.csv")
        result = analyzer.load_data()

        self.assertIn("Hour", result.columns)
        self.assertIn("DayOfWeek", result.columns)
        self.assertIn("Month", result.columns)
        self.assertIn("Year", result.columns)
        self.assertEqual(result.loc[0, "Year"], 2020)


if __name__ == "__main__":
    unittest.main()