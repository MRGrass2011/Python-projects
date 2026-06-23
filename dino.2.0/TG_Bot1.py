import telebot

token="8904244616:AAE2G1nImkJGBL5F0KJ1btjxgkI04TTg_Z8"

bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Salam popolam, Chye nado?")
    
#STICKER
@bot.message_handler(content_types=['sticker'])
def sticker(message):
    bot.send_message(message.chat.id, "Opa sps, kakoy krasiviy sticker)))")
    bot.send_sticker(message.chat.id, message.sticker.file_id)

#/help, выводит список команд
@bot.message_handler(commands=['help'])
def help(message):
    bot.send_message(message.chat.id, "Список команд:\n/start - начать общение с ботом\n/help - список команд\n/sticker - отправить стикер")


bot.infinity_polling()