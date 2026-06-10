import requests
from config import API_KEY, BASE_URL


def current_weather(city):
    url = f"{BASE_URL}weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)

    if response.status_code != 200:
        print("\nCity not found or API key error.")
        return

    data = response.json()

    print("\n========== CURRENT WEATHER ==========")
    print("City        :", data["name"])
    print("Country     :", data["sys"]["country"])
    print("Temperature :", data["main"]["temp"], "°C")
    print("Humidity    :", data["main"]["humidity"], "%")
    print("Pressure    :", data["main"]["pressure"], "hPa")
    print("Wind Speed  :", data["wind"]["speed"], "m/s")
    print("Condition   :", data["weather"][0]["description"])
    print("=====================================")


def weather_forecast(city):
    url = f"{BASE_URL}forecast?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)

    if response.status_code != 200:
        print("\nForecast not available.")
        return

    data = response.json()

    print("\n========== 5-DAY FORECAST ==========")

    for item in data["list"][:10]:
        print(
            item["dt_txt"],
            "|",
            item["main"]["temp"],
            "°C |",
            item["weather"][0]["description"],
        )

    print("=====================================")


def main():
    print("====================================")
    print("      WEATHER APP CLI")
    print("      CodTech Internship")
    print("====================================")

    city = input("Enter City Name: ")

    current_weather(city)
    weather_forecast(city)


main()