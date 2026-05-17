from src.weather import HolidayDestination

print("--- Ferien-Wetter Demo ---")
dest = HolidayDestination("Barcelona", "Ferien")
print(f"Lade Daten für {dest.name}...")

if dest.fetch_weather_data():
    print("Erfolgreich geladen! Hier sind die ersten 5 Tage:\n")

    print(dest.df[['time', 'temperature_2m_max', 'temperature_2m_min']].head())

    avg_max = dest.df['temperature_2m_max'].mean()
    print(f"\nØ Max-Temperatur: {avg_max:.1f} °C")
else:
    print("Fehler beim Laden.")
