import io
import base64
import requests
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


class Location:
    def __init__(self, name):
        self.name = name
        self.lat = None
        self.lon = None
        self.df = None

    def has_coordinates(self):
        return self.lat is not None and self.lon is not None

    def fetch_weather_data(self):
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={self.name}&count=1&language=de"
        try:
            geo_data = requests.get(geo_url, timeout=5).json()
            if "results" not in geo_data:
                raise ValueError("Ort nicht gefunden.")

            result = geo_data["results"][0]
            self.lat = result["latitude"]
            self.lon = result["longitude"]

            country = result.get("country", "")
            self.name = f"{result['name']} ({country})" if country else result["name"]

            weather_url = "https://archive-api.open-meteo.com/v1/archive"
            params = {
                "latitude": self.lat,
                "longitude": self.lon,
                "start_date": "2025-06-01",
                "end_date": "2025-08-31",
                "daily": "temperature_2m_max,temperature_2m_min",
                "timezone": "Europe/Berlin"
            }
            weather_res = requests.get(weather_url, params=params, timeout=10)
            weather_res.raise_for_status()

            data = weather_res.json()
            df = pd.DataFrame(data["daily"])
            df["time"] = pd.to_datetime(df["time"])
            self.df = df
            return True

        except (requests.RequestException, ValueError) as e:
            print(f"Fehler beim Wetter-Abruf: {e}")
            return False


class HolidayDestination(Location):
    def __init__(self, name, activity):
        super().__init__(name)
        self.activity = activity

    def get_summary(self):
        return f"Ziel: {self.name} | Geplante Aktivität: {self.activity}"


class WeatherVisualizer:
    def __init__(self, location):
        self.location = location

    def generate_html_plot(self):
        if self.location.df is None:
            return None

        df = self.location.df
        plt.figure(figsize=(8, 4))
        plt.plot(df["time"], df["temperature_2m_max"], color="red", linewidth=2, label="Max Temp")
        plt.plot(df["time"], df["temperature_2m_min"], color="blue", linewidth=2, label="Min Temp")

        plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%d.%m.%Y"))
        plt.gcf().autofmt_xdate()

        plt.title(f"Tägliche Temperaturen in {self.location.name}")
        plt.ylabel("Temperatur (°C)")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()

        img = io.BytesIO()
        plt.savefig(img, format="png")
        img.seek(0)
        plt.close()
        return base64.b64encode(img.getvalue()).decode("utf8")
