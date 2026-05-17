# Wetter Check (Sommer 2025)

Dieses Projekt analysiert historische Wetterdaten vom Sommer 2025 (01.06.2025 bis 31.08.2025) 
für beliebige Ferienorte mithilfe der Open-Meteo API. Es zeigt die minimale und maximale Temperatur
der einzelnen Tage an und berechnet die minimale und maximale Durchschnittstemperatur.

## Voraussetzung
- Python 3.9 oder höher (getestet mit python 3.13.12)

## Installation & Start
1. Installiere die benötigten Pakete im Terminal: `pip install -r requirements.txt`
2. Starte die Web-App: `python app.py` (Browser: http://127.0.0.1:5000)
3. Oder starte das Demo-Skript: `python demo.py`

## Projektstruktur
- `src/weather.py`: Enthält die OOP-Logik.
- `app.py`: Der Flask-Webserver.
- `demo.py`: Ein einfaches Skript, das die Logik in der Konsole zeigt.
- `tests/test_weather.py`: Unit-Tests.
