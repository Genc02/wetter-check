from flask import Flask, render_template, request
from src.weather import HolidayDestination, WeatherVisualizer

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        city_name = request.form.get("city", "").strip()
        if not city_name:
            return render_template("index.html", error="Bitte einen Ort eingeben.")

        loc = HolidayDestination(city_name, "Ferien")

        if loc.fetch_weather_data():
            avg_max_temp = round(loc.df["temperature_2m_max"].mean(), 1)
            avg_min_temp = round(loc.df["temperature_2m_min"].mean(), 1)

            visualizer = WeatherVisualizer(loc)
            plot_url = visualizer.generate_html_plot()

            return render_template("index.html", city=loc.name, avg_max_temp=avg_max_temp,
                                   avg_min_temp=avg_min_temp, plot_url=plot_url, activity=loc.activity)
        else:
            return render_template('index.html', error=f"Der Ort '{city_name}' existiert nicht.")
    return render_template("index.html")


if __name__ == "__main__":
    print("Starte Webserver auf http://127.0.0.1:5000")
    app.run(debug=True)
