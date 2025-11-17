import os
from pyrogram import Client
from pytgcalls import PyTgCalls
from telebot import TeleBot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ================================
#  PASTE YOUR DETAILS BELOW
# ================================
API_ID = 17887772
API_HASH = "606339e3d096589bbf913371fbf59b3b"
BOT_TOKEN = "8551353463:AAEXkHwlLH_Mu-67_Gca_Mn1M4GE4pxSeSo"
# ================================

bot = TeleBot(BOT_TOKEN)

app = Client(
    "vc_music_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

call = PyTgCalls(app)

queue = {}


# START COMMAND WITH CUTE MESSAGE
@bot.message_handler(commands=["start"])
def start_msg(message):
    mk = InlineKeyboardMarkup()
    mk.add(
        InlineKeyboardButton("🌸 Owner", url="https://t.me/zrov_clan"),
        InlineKeyboardButton("➕ Add Me To Your Group", url=f"https://t.me/{bot.get_me().username}?startgroup=true")
    )

    text = (
        "💗 **Welcome Sweetheart!**\n\n"
        "I'm your **Advanced Telegram VC Music Bot**.\n"
        "I can play songs in **group voice chat** with professional quality.\n\n"
        "✨ **Commands:**\n"
        "/play song name – Play music\n"
        "/skip – Skip current track\n"
        "/stop – Stop streaming\n\n"
        "Made with love by **@zrov_clan** 💞"
    )
    bot.reply_to(message, text, reply_markup=mk, parse_mode="Markdown")


# PLAY COMMAND
@bot.message_handler(commands=["play"])
def play_cmd(message):
    chat_id = message.chat.id
    text = message.text.split(" ", 1)

    if len(text) < 2:
        bot.reply_to(message, "❌ Give a song name!\nExample: `/play despacito`", parse_mode="Markdown")
        return

    song = text[1]
    bot.reply_to(message, f"🎶 Searching: **{song}** ...", parse_mode="Markdown")

    # Dummy audio path (replace if needed)
    audio_file = "song.mp3"

    queue.setdefault(chat_id, []).append(audio_file)

    if len(queue[chat_id]) == 1:
        call.join_group_call(chat_id, audio_file)
        bot.send_message(chat_id, f"▶️ Now Playing: **{song}**", parse_mode="Markdown")
    else:
        bot.send_message(chat_id, f"📝 Added to queue: **{song}**", parse_mode="Markdown")


# SKIP COMMAND
@bot.message_handler(commands=["skip"])
def skip_cmd(message):
    chat_id = message.chat.id

    if not queue.get(chat_id):
        bot.reply_to(message, "❌ No song is playing.")
        return

    queue[chat_id].pop(0)

    if queue[chat_id]:
        next_song = queue[chat_id][0]
        call.join_group_call(chat_id, next_song)
        bot.send_message(chat_id, f"⏭ Skipped! Now playing next song.")
    else:
        call.leave_group_call(chat_id)
        bot.send_message(chat_id, "⏹ Queue finished.")


# STOP COMMAND
@bot.message_handler(commands=["stop"])
def stop_cmd(message):
    chat_id = message.chat.id
    queue[chat_id] = []

    call.leave_group_call(chat_id)
    bot.send_message(chat_id, "⛔ Streaming stopped.")


print("BOT IS RUNNING...")
app.start()
bot.polling(none_stop=True)