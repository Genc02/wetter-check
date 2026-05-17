import os
import sys
import unittest

import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.weather import Location, HolidayDestination, WeatherVisualizer


class TestWeatherApp(unittest.TestCase):
    def test_inheritance_and_init(self):
        """Testet die OOP-Vererbung."""
        dest = HolidayDestination("Zürich", "City Trip")
        self.assertEqual(dest.name, "Zürich")
        self.assertEqual(dest.activity, "City Trip")
        self.assertIsInstance(dest, Location)

        self.assertEqual(dest.get_summary(), "Ziel: Zürich | Geplante Aktivität: City Trip")

        self.assertFalse(dest.has_coordinates())
        dest.lat, dest.lon = 47.37, 8.54
        self.assertTrue(dest.has_coordinates())

    def test_api_robustness(self):
        """Testet die Fehlerbehandlung bei falscher Eingabe."""
        loc = HolidayDestination("Invalid_City_Name_XYZ", "None")
        result = loc.fetch_weather_data()
        self.assertFalse(result)
        self.assertIsNone(loc.df)

    def test_pandas_and_visualization(self):
        """Testet Pandas & Diagramme mit künstlichen Daten (Mock)."""
        df = pd.DataFrame({
            "time": pd.to_datetime(["2025-06-01", "2025-06-02"]),
            "temperature_2m_max": [25.0, 30.0],
            "temperature_2m_min": [15.0, 20.0]
        })

        loc = Location("TestCity")
        loc.df = df
        visualizer = WeatherVisualizer(loc)
        plot_base64 = visualizer.generate_html_plot()

        self.assertIsInstance(plot_base64, str)
        self.assertTrue(len(plot_base64) > 100)


if __name__ == '__main__':
    unittest.main()
