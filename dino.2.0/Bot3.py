
import types

import telebot
import requests

token = "8823895466:AAFWZk6WRvJeNeQWU5f2McvHEKIFggsuCzE"
weather_api_key = "5241755173f84c34aca61836261406"

bot = telebot.TeleBot(token)

#interactive menu, prognoza pogody, aktualna pogoda, prognoza na 5 dni, prognoza na 10 dni, prognoza na 14 dni

def get_weather(city):
    try:
        url = f'https://api.weatherapi.com/v1/current.json?key={weather_api_key}&q={city}&aqi=no'
        response = requests.get(url)
        data = response.json()
        return data
    except Exception:
        return None
    

@bot.message_handler(commands=['start'])
async def send_welcome(message: types.Message):
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=[
        [types.KeyboardButton(text="Прогноз погоды"),
         types.KeyboardButton(text="Актуальная погода")],
    ])
    bot.reply_to(message, "Добро пожаловать! Выберите действие:", reply_markup=keyboard)

@bot.message_handler(func=lambda message: True)
async def send_weather(message: types.Message):
    city = message.text.strip()
    weather_data = get_weather(city)
    if weather_data:
        location = weather_data['location']['name']
        country = weather_data['location']['country']
        current_temp = weather_data['current']['temp_c']
        weather_desc = weather_data['current']['condition']['text']
        humidity = weather_data['current']['humidity']
        wind_speed = weather_data['current']['wind_kph']

        weather_report = (
            f"Current weather in {location}, {country}:\n"
            f"Description: {weather_desc}\n"
            f"Temperature: {current_temp}°C\n"
            f"Humidity: {humidity}%\n"
            f"Wind speed: {wind_speed} kph"
        )
    else:
        weather_report = "Error!: Unable to fetch weather data!"

    bot.reply_to(message, weather_report)

@bot.message_handler(func=lambda message: True)
async def send_weather(message: types.Message):
    city = message.text.strip()
    weather_data = get_weather(city)
    if weather_data:
        location = weather_data['location']['name']
        country = weather_data['location']['country']
        current_temp = weather_data['current']['temp_c']
        weather_desc = weather_data['current']['condition']['text']
        humidity = weather_data['current']['humidity']
        wind_speed = weather_data['current']['wind_kph']

        weather_report = (
            f"Current weather in {location}, {country}:\n"
            f"Description: {weather_desc}\n"
            f"Temperature: {current_temp}°C\n"
            f"Humidity: {humidity}%\n"
            f"Wind speed: {wind_speed} kph"
        )
    else:
        weather_report = "Error!: Unable to fetch weather data!"

    bot.reply_to(message, weather_report)


bot.infinity_polling()