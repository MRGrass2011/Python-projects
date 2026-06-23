import telebot
import requests
from telebot import types

bot = telebot.TeleBot('8855446990:AAEEnxaFjWNTRry62baDwZtlGERjcsv4MKk')
API_KEY = 'c9f6ea15162c7cc0aede4d19'

currencies = ['USD', 'EUR', 'RUB', 'KZT', 'CNY']
user_data = {}  # Храним: {'lang': 'RU', 'base': 'USD', 'target': 'KZT'}

def get_kb():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True, row_width=3)
    markup.add(*[types.KeyboardButton(c) for c in currencies])
    return markup

@bot.message_handler(commands=['help'])
def send_help(message):
    lang = user_data.get(message.chat.id, {}).get('lang', 'RU')
    if lang == 'RU':
        bot.reply_to(message, "🤖 Напиши /start для пошагового обмена или отправь текст, например: 100 USD KZT")
    else:
        bot.reply_to(message, "🤖 Type /start to convert or send text like: 100 USD KZT")

@bot.message_handler(commands=['start'])
def start_lang(message):
    user_data[message.chat.id] = {'lang': 'RU', 'base': None, 'target': None}
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add("🇷🇺 Ру", "🇺🇸 En")
    bot.send_message(message.chat.id, "Выбери язык / Select lang:", reply_markup=markup)
    bot.register_next_step_handler(message, step_1_base)

def step_1_base(message):
    cid = message.chat.id
    user_data[cid]['lang'] = 'EN' if "En" in message.text else 'RU'
    
    txt = "Выбери **исходную** валюту:" if user_data[cid]['lang'] == 'RU' else "Select **source** currency:"
    bot.send_message(cid, txt, reply_markup=get_kb(), parse_mode="Markdown")
    bot.register_next_step_handler(message, step_2_target)

def step_2_target(message):
    cid = message.chat.id
    user_data[cid]['base'] = message.text.upper()
    
    txt = "Выбери **целевую** валюту:" if user_data[cid]['lang'] == 'RU' else "Select **target** currency:"
    bot.send_message(cid, txt, reply_markup=get_kb(), parse_mode="Markdown")
    bot.register_next_step_handler(message, step_3_amount)

# НОВЫЙ ШАГ: Запрашиваем сумму
def step_3_amount(message):
    cid = message.chat.id
    user_data[cid]['target'] = message.text.upper()
    
    txt = "Введите **сумму** для перевода:" if user_data[cid]['lang'] == 'RU' else "Enter **amount** to convert:"
    # Прячем клавиатуру, чтобы юзер спокойно ввел цифры вручную
    bot.send_message(cid, txt, reply_markup=types.ReplyKeyboardRemove(), parse_mode="Markdown")
    bot.register_next_step_handler(message, step_4_result)

# Считаем результат с учетом суммы
def step_4_result(message):
    cid = message.chat.id
    base = user_data[cid]['base']
    target = user_data[cid]['target']
    lang = user_data[cid]['lang']
    
    try:
        amount = float(message.text)  # Проверяем, что ввели число
    except ValueError:
        txt = "Ошибка! Введите число цифрами. Начните заново с /start." if lang == 'RU' else "Error! Enter a valid number. Restart with /start."
        bot.send_message(cid, txt)
        return

    res = requests.get(f'https://v6.exchangerate-api.com/v6/{API_KEY}/pair/{base}/{target}').json()
    rate = res.get('conversion_rate')
    
    if rate:
        total = amount * rate
        txt = f"📈 **Результат:** {amount} {base} = {total:.2f} {target}"
    else:
        txt = "Ошибка API" if lang == 'RU' else "API Error"
        
    bot.send_message(cid, txt, parse_mode="Markdown")

# Для быстрого ввода текстом
@bot.message_handler(func=lambda m: len(m.text.split()) == 3)
def text_rate(message):
    p = message.text.split()
    try:
        amount = float(p[0])
        base = p[1].upper()
        target = p[2].upper()
        res = requests.get(f'https://v6.exchangerate-api.com/v6/{API_KEY}/pair/{base}/{target}').json()
        rate = res.get('conversion_rate')
        if rate:
            bot.reply_to(message, f"📈 {amount} {base} = {amount * rate:.2f} {target}")
        else:
            bot.reply_to(message, "Ошибка получения курса.")
    except ValueError:
        bot.reply_to(message, "Неверный формат. Пример: 100 USD KZT")

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.reply_to(message, "Неизвестный формат. Напиши /help")

if __name__ == '__main__':
    bot.polling(none_stop=True)
    