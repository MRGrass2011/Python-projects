import telebot
import requests
from telebot import types

# Токены
TOKEN = "8890801792:AAEBnGz2ePSYnRtrL3LVU9U2mCYT8MK0hdA"
WEATHER_API_KEY = "5241755173f84c34aca61836261406"

bot = telebot.TeleBot(TOKEN)


# --- ФУНКЦИИ ДЛЯ РАБОТЫ С API ---

def get_current_weather(city):
    """Получение текущей погоды (Задание 1)"""
    try:
        url = f'https://api.weatherapi.com/v1/current.json?key={WEATHER_API_KEY}&q={city}&aqi=no&lang=ru'
        response = requests.get(url, timeout=10)
        
        if response.status_code == 400:
            return "Ошибка: Город не найден. Проверьте правильность написания."
            
        response.raise_for_status()
        data = response.json()
        
        location = data['location']['name']
        country = data['location']['country']
        current_temp = data['current']['temp_c']
        weather_desc = data['current']['condition']['text']
        humidity = data['current']['humidity']
        wind_speed = data['current']['wind_kph']

        return (
            f" Current weather in {location}, {country}:\n"
            f"Description: {weather_desc}\n"
            f"Temperature: {current_temp}°C\n"
            f"Humidity: {humidity}%\n"
            f"Wind speed: {wind_speed} kph"
        )
    except requests.exceptions.RequestException:
        return 'Error!: Unable to fetch weather data!'


def get_weather_forecast(city, days=3):
    """Получение прогноза погоды на несколько дней вперед (Задание 3)"""
    try:
        # Используем эндпоинт forecast.json и параметр days=3
        url = f'https://api.weatherapi.com/v1/forecast.json?key={WEATHER_API_KEY}&q={city}&days={days}&aqi=no&lang=ru'
        response = requests.get(url, timeout=10)
        
        if response.status_code == 400:
            return "Ошибка: Город не найден для прогноза."
            
        response.raise_for_status()
        data = response.json()
        
        location = data['location']['name']
        country = data['location']['country']
        
        forecast_report = f"📅 Прогноз погоды в {location}, {country} на {days} дня(ей):\n"
        
        # Перебираем дни из ответа API
        for day_data in data['forecast']['forecastday']:
            date = day_data['date']
            max_temp = day_data['day']['maxtemp_c']
            min_temp = day_data['day']['mintemp_c']
            condition = day_data['day']['condition']['text']
            
            forecast_report += (
                f"\n--- {date} ---\n"
                f" Condition: {condition}\n"
                f" Max Temp: {max_temp}°C\n"
                f" Min Temp: {min_temp}°C\n"
            )
            
        return forecast_report
        
    except requests.exceptions.RequestException:
        return 'Error!: Unable to fetch weather forecast!'


# --- ОБРАБОТЧИКИ КОМАНД И ХЭНДЛЕРЫ ---

@bot.message_handler(commands=['start'])
def send_welcome(message):
    # Создаем интерактивные кнопки для выбора города (Задание 2)
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton("Москва")
    btn2 = types.KeyboardButton("Астана")
    btn3 = types.KeyboardButton("Алматы")
    btn4 = types.KeyboardButton("Прогноз на 3 дня") # Кнопка-переключатель или опция
    markup.add(btn1, btn2, btn3, btn4)
    
    bot.reply_to(
        message, 
        "Введите название города вручную или выберите из списка кнопок ниже:", 
        reply_markup=markup
    )


# ОДИН ЕДИНСТВЕННЫЙ хэндлер для текстовых сообщений (Дубликат удален!)
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    text = message.text.strip()
    
    # Небольшая логика для кнопки прогноза
    if text == "Прогноз на 3 дня":
        bot.reply_to(message, "Напишите название города, для которого хотите увидеть прогноз на 3 дня (например: 'Прогноз Москва'):")
        return
        
    # Если пользователь хочет именно прогноз (написал "Прогноз Город")
    if text.lower().startswith("прогноз "):
        city = text[8:].strip()
        if city:
            report = get_weather_forecast(city, days=3)
            bot.reply_to(message, report)
        else:
            bot.reply_to(message, "Пожалуйста, укажите город после слова 'Прогноз '. Пример: Прогноз Астана")
    else:
        # По умолчанию выдаем текущую погоду
        report = get_current_weather(text)
        bot.reply_to(message, report)


# Запуск бота
if __name__ == "__main__":
    print("Бот успешно запущен и ждет сообщений...")
    bot.infinity_polling()