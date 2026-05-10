import telebot
import os
import random

TOKEN = "8797655017:AAH0TyktbPZM-gyv7G0cUpx53x1Eaw7gf34"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "HII, WELCOME TO OUR BOT START USING THIS BOT FOR LISTENING PHONK ADS FREE BOT USE THIS COMMAND /phonk")

@bot.message_handler(commands=['phonk'])
def phonk(message):

    songs = os.listdir("phonk")

    mp3_songs = [song for song in songs if song.endswith(".mp3")]

    random_song = random.choice(mp3_songs)

    audio = open(f"phonk/{random_song}", "rb")

    bot.send_audio(message.chat.id, audio)

bot.infinity_polling()
