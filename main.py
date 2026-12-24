import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
import telebot

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN жоқ! Render Environment бөлімін тексеріңіз.")

bot = telebot.TeleBot(TOKEN)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is running!")

    def log_message(self, *args):
        pass


def run_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), Handler)
    server.serve_forever()


@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "Сәлем! ❤️ Dorama83 көмекшісіне қош келдің!")


@bot.message_handler(commands=["followers"])
def followers(message):
    bot.reply_to(message, "Күн сайын сапалы видео жарияла! Жаңа идеялар қолданып көр ❤️")


@bot.message_handler(commands=["likes"])
def likes(message):
    bot.reply_to(message, "Қызықты видео жаса, көрермендердің пікіріне жауап бер!")


@bot.message_handler(commands=["views"])
def views(message):
    bot.reply_to(message, "Видеоның алғашқы секундтарын тартымды жаса! 🎬")


@bot.message_handler(commands=["video"])
def video(message):
    bot.reply_to(message, "Идея: сүйікті дорамаңдағы ең әсерлі 3 көріністі көрсет!")


@bot.message_handler(commands=["help"])
def help_command(message):
    bot.reply_to(message, "Командалар:\n/start\n/followers\n/likes\n/views\n/video\n/help")


if __name__ == "__main__":
    threading.Thread(target=run_server, daemon=True).start()
    print("Dorama83 bot іске қосылды!")
    bot.infinity_polling(skip_pending=True)
