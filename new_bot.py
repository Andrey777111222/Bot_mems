import telebot  
import os
import random
from Bot_logect import get_duck_image_url
    # Замени 'TOKEN' на токен твоего бота
    # Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("ТОКЕН")
    
@bot.message_handler(commands=['start'])
def send_welcome(message):
        bot.reply_to(message,  f'Привет! Я бот {bot.get_me().first_name}! Введи команду: /bye - попрощаться, /hello - поздороваться, /mems - показать мемы, /duck - случайные утки')
    
@bot.message_handler(commands=['hello'])
def send_hello(message):
        bot.reply_to(message, "Привет! Как дела?")
    
@bot.message_handler(commands=['bye'])
def send_bye(message):
        bot.reply_to(message, "Пока! Удачи!")
@bot.message_handler(commands=['mems'])
def send_mems(message):
    random_image = random.choice(os.listdir('images'))
    with open(f'images/{random_image}', 'rb') as f:  
        bot.send_photo(message.chat.id, f)
@bot.message_handler(commands=['duck'])
def duck(message):
        '''По команде duck вызывает функцию get_duck_image_url и отправляет URL изображения утки'''
        image_url = get_duck_image_url()
        bot.reply_to(message, image_url)
    
@bot.message_handler(func=lambda message: True)
def echo_all(message):
        bot.reply_to(message, message.text)


bot.polling()