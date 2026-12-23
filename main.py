import telebot
import os

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Сәлем! ❤️ Dorama83 көмекшісіне қош келдің!")

@bot.message_handler(commands=['followers'])
def followers(message):
    bot.reply_to(message, "Жазылушы көбейту үшін күн сайын сапалы видео жарияла! ❤️")

@bot.message_handler(commands=['likes'])
def likes(message):
    bot.reply_to(message, "Көрерменге қызықты видео жаса және пікірлерге жауап бер!")

@bot.message_handler(commands=['views'])
def views(message):
    bot.reply_to(message, "TikTok-та тренд дыбыстар мен қызықты бастамаларды қолдан!")

@bot.message_handler(commands=['video'])
def video(message):
    bot.reply_to(message, "Видео идеясы: бүгін көрген дорамаңдағы ең әсерлі 3 сәтті көрсет!")

@bot.message_handler(commands=['help'])
def help(message):
    bot.reply_to(message, "Командалар: /start /followers /likes /views /video")

bot.infinity_polling()
