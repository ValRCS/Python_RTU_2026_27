import sys
from api_tools import WEATHER_URL, get_json, load_sample, weather_pairs

if "--live" in sys.argv:
    data = get_json(WEATHER_URL, {"latitude": 56.95, "longitude": 24.11,
                    "hourly": "temperature_2m", "timezone": "Europe/Riga",
                    "forecast_days": 1})
    print("Tiešsaistes prognoze")
else:
    data = load_sample("api_weather_sample.json")
    print("Fiktīvs piemērs, nevis prognoze")
pairs = weather_pairs(data)
temps = [temp for _, temp in pairs]
if temps:
    print("Min, max, vidēji:", min(temps), max(temps), sum(temps) / len(temps))
if "--plot" in sys.argv and pairs:
    import matplotlib.pyplot as plt
    plt.plot([time[11:16] for time, _ in pairs], temps, marker="o")
    plt.ylabel("Temperatūra (°C)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
