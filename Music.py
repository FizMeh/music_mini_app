
import json
import telebot
from telebot import types
from pathlib import Path
from urllib.parse import quote_plus

# ==========================================
# НАСТРОЙКИ
# ==========================================

TOKEN = "9014240227:AAEgdVaIz2FN_xD3-yOTFLI1-9qnJzu2zP4"

WEB_APP_URL = "ВСТАВЬ_ССЫЛКУ_GITHUB_PAGES"

bot = telebot.TeleBot(TOKEN)

BASE_DIR = Path(__file__).resolve().parent
IMAGES = BASE_DIR / "images"


# ==========================================
# МУЗЫКАЛЬНЫЙ КАТАЛОГ
# ==========================================

MUSIC = {
    "rock": {
        "name": "Рок",
        "image": "rock.jpg",
        "similar": [
            "Альтернативный рок",
            "Метал",
            "Панк-рок",
            "Гранж"
        ],
        "artists": ["Queen", "Nirvana", "AC/DC"]
    },

    "pop": {
        "name": "Поп",
        "image": "pop.jpg",
        "similar": [
            "Дэнс-поп",
            "Синти-поп",
            "Инди-поп"
        ],
        "artists": ["The Weeknd", "Dua Lipa", "Taylor Swift"]
    },

    "rap": {
        "name": "Рэп",
        "image": "rap.jpg",
        "similar": [
            "Трэп",
            "Олдскул",
            "Дрилл"
        ],
        "artists": ["Eminem", "Drake", "Kendrick Lamar"]
    },

    "electronic": {
        "name": "Электронная музыка",
        "image": "electronic.jpg",
        "similar": [
            "Хаус",
            "Техно",
            "Дабстеп"
        ],
        "artists": ["Avicii", "David Guetta", "Alan Walker"]
    },

    "jazz": {
        "name": "Джаз",
        "image": "jazz.jpg",
        "similar": [
            "Свинг",
            "Бибоп",
            "Смус-джаз"
        ],
        "artists": ["Miles Davis", "Louis Armstrong", "Ella Fitzgerald"]
    },

    "classical": {
        "name": "Классика",
        "image": "classical.jpg",
        "similar": [
            "Барокко",
            "Романтизм",
            "Симфоническая музыка"
        ],
        "artists": ["Mozart", "Beethoven", "Chopin"]
    }
}


# ==========================================
# РЕКОМЕНДАЦИИ
# ==========================================

RECOMMENDATIONS = {
    "rock": {
        "artist": "Queen",
        "song": "Bohemian Rhapsody",
        "advice": (
            "Начни знакомство с классическим роком "
            "с легендарной композиции Queen. "
            "Обрати внимание на смену музыкальных частей "
            "и вокальные гармонии."
        )
    },

    "pop": {
        "artist": "The Weeknd",
        "song": "Blinding Lights",
        "advice": (
            "Попробуй послушать Blinding Lights. "
            "Это отличный пример сочетания современной "
            "поп-музыки и ретро-звучания."
        )
    },

    "rap": {
        "artist": "Eminem",
        "song": "Lose Yourself",
        "advice": (
            "Послушай Lose Yourself. "
            "Обрати внимание на ритм, рифмы "
            "и подачу текста."
        )
    },

    "electronic": {
        "artist": "Avicii",
        "song": "The Nights",
        "advice": (
            "Начни с The Nights. Композиция отлично "
            "передаёт атмосферу мелодичной электронной музыки."
        )
    },

    "jazz": {
        "artist": "Louis Armstrong",
        "song": "What a Wonderful World",
        "advice": (
            "Попробуй классический джаз Louis Armstrong. "
            "Обрати внимание на тембр голоса "
            "и инструментальное сопровождение."
        )
    },

    "classical": {
        "artist": "Ludwig van Beethoven",
        "song": "Moonlight Sonata",
        "advice": (
            "Послушай Лунную сонату. Это хорошее знакомство "
            "с выразительной классической музыкой."
        )
    }
}


# ==========================================
# ОТПРАВКА ИЗОБРАЖЕНИЙ
# ==========================================

def send_image(chat_id, image, caption, keyboard):
    path = IMAGES / image

    if path.exists():
        with open(path, "rb") as photo:
            bot.send_photo(
                chat_id,
                photo,
                caption=caption,
                reply_markup=keyboard
            )
    else:
        bot.send_message(
            chat_id,
            caption + "\n\n(Изображение не найдено: " + image + ")",
            reply_markup=keyboard
        )


# ==========================================
# КНОПКА ОТКРЫТИЯ MINI APP
# ==========================================

def show_app_button(chat_id):
    keyboard = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    button = types.KeyboardButton(
        text="🎧 Открыть Music World",
        web_app=types.WebAppInfo(url=WEB_APP_URL)
    )

    keyboard.add(button)

    bot.send_message(
        chat_id,
        "🎵 Хочешь получить персональную "
        "музыкальную рекомендацию?\n\n"
        "Открой Music World и выбери любимый жанр!",
        reply_markup=keyboard
    )


# ==========================================
# ГЛАВНОЕ МЕНЮ КАТАЛОГА
# ==========================================

def show_genres(chat_id):
    keyboard = types.InlineKeyboardMarkup(row_width=2)

    for key, genre in MUSIC.items():
        keyboard.add(
            types.InlineKeyboardButton(
                text="🎵 " + genre["name"],
                callback_data="genre_" + key
            )
        )

    send_image(
        chat_id,
        "music.jpg",
        "🎧 Добро пожаловать в музыкальный каталог!\n\n"
        "Выбери интересующий тебя музыкальный жанр:",
        keyboard
    )


# ==========================================
# ВЫБОР ЖАНРА
# ==========================================

def show_similar(chat_id, key):
    genre = MUSIC[key]

    keyboard = types.InlineKeyboardMarkup(row_width=2)

    for i, subgenre in enumerate(genre["similar"]):
        keyboard.add(
            types.InlineKeyboardButton(
                text="🎼 " + subgenre,
                callback_data=f"sub_{key}_{i}"
            )
        )

    keyboard.add(
        types.InlineKeyboardButton(
            text="🎤 Исполнители",
            callback_data="artists_" + key
        )
    )

    keyboard.add(
        types.InlineKeyboardButton(
            text="⬅️ Главное меню",
            callback_data="home"
        )
    )

    send_image(
        chat_id,
        genre["image"],
        f"🎵 Жанр: {genre['name']}\n\n"
        "Выбери похожее музыкальное направление "
        "или посмотри популярных исполнителей:",
        keyboard
    )


# ==========================================
# ВЫБОР ПОДЖАНРА
# ==========================================

def show_subgenre(chat_id, key, index):
    genre = MUSIC[key]
    subgenre = genre["similar"][index]

    keyboard = types.InlineKeyboardMarkup()

    keyboard.add(
        types.InlineKeyboardButton(
            text="🎤 Исполнители",
            callback_data="artists_" + key
        )
    )

    keyboard.add(
        types.InlineKeyboardButton(
            text="⬅️ Назад",
            callback_data="genre_" + key
        )
    )

    send_image(
        chat_id,
        genre["image"],
        f"🎼 Направление: {subgenre}\n\n"
        f"Это одно из направлений жанра {genre['name']}.\n"
        "Можешь посмотреть исполнителей этого жанра:",
        keyboard
    )


# ==========================================
# ИСПОЛНИТЕЛИ
# ==========================================

def show_artists(chat_id, key):
    genre = MUSIC[key]

    keyboard = types.InlineKeyboardMarkup()

    for artist in genre["artists"]:
        url = (
            "https://www.youtube.com/results?search_query="
            + quote_plus(artist)
        )

        keyboard.add(
            types.InlineKeyboardButton(
                text="🎤 " + artist,
                url=url
            )
        )

    keyboard.add(
        types.InlineKeyboardButton(
            text="⬅️ Назад",
            callback_data="genre_" + key
        )
    )

    send_image(
        chat_id,
        genre["image"],
        f"🎤 Исполнители жанра «{genre['name']}»:\n\n"
        "Нажми на имя исполнителя, чтобы найти его музыку:",
        keyboard
    )


# ==========================================
# ОБРАБОТКА РЕКОМЕНДАЦИИ ИЗ MINI APP
# ==========================================

@bot.message_handler(content_types=["web_app_data"])
def handle_recommendation(message):

    try:
        data = json.loads(message.web_app_data.data)

        if data.get("type") != "recommendation":
            return

        genre_name = data.get("genre")

        # Находим ключ выбранного жанра
        genre_key = None

        for key, genre in MUSIC.items():
            if genre["name"] == genre_name:
                genre_key = key
                break

        if genre_key is None:
            bot.send_message(
                message.chat.id,
                "Не удалось определить музыкальный жанр."
            )
            return

        recommendation = RECOMMENDATIONS[genre_key]

        text = (
            "🎧 ТВОЯ МУЗЫКАЛЬНАЯ РЕКОМЕНДАЦИЯ\n"
            "━━━━━━━━━━━━━━━━━━\n\n"
            f"🎵 Жанр: {genre_name}\n\n"
            f"🎤 Исполнитель: {recommendation['artist']}\n\n"
            f"💿 Композиция: {recommendation['song']}\n\n"
            "💡 МУЗЫКАЛЬНЫЙ СОВЕТ:\n"
            f"{recommendation['advice']}\n\n"
            "━━━━━━━━━━━━━━━━━━\n"
            "Приятного прослушивания! 🎶"
        )

        keyboard = types.InlineKeyboardMarkup()

        search_url = (
            "https://www.youtube.com/results?search_query="
            + quote_plus(
                recommendation["artist"] + " "
                + recommendation["song"]
            )
        )

        keyboard.add(
            types.InlineKeyboardButton(
                text="▶️ Найти композицию",
                url=search_url
            )
        )

        bot.send_message(
            message.chat.id,
            text,
            reply_markup=keyboard
        )

        print(
            f"Рекомендация отправлена: {genre_name}"
        )

    except (ValueError, TypeError, KeyError) as error:
        print("Ошибка обработки рекомендации:", error)

        bot.send_message(
            message.chat.id,
            "Не удалось обработать рекомендацию. "
            "Попробуй ещё раз."
        )


# ==========================================
# ЗАПУСК БОТА
# ==========================================

@bot.message_handler(commands=["start"])
def start(message):
    show_app_button(message.chat.id)
    show_genres(message.chat.id)


# ==========================================
# ПРИВЕТСТВИЕ
# ==========================================

@bot.message_handler(content_types=["text"])
def greeting(message):

    if message.text.lower().strip() in [
        "привет",
        "здравствуйте",
        "начать",
        "музыка"
    ]:
        show_genres(message.chat.id)


# ==========================================
# ОБРАБОТКА INLINE-КНОПОК
# ==========================================

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):

    data = call.data
    chat_id = call.message.chat.id

    bot.answer_callback_query(call.id)

    if data == "home":
        show_genres(chat_id)

    elif data.startswith("genre_"):
        key = data.replace("genre_", "", 1)

        if key in MUSIC:
            show_similar(chat_id, key)

    elif data.startswith("sub_"):
        parts = data.split("_")

        if len(parts) != 3:
            return

        key = parts[1]

        try:
            index = int(parts[2])
        except ValueError:
            return

        if key in MUSIC and 0 <= index < len(MUSIC[key]["similar"]):
            show_subgenre(chat_id, key, index)

    elif data.startswith("artists_"):
        key = data.replace("artists_", "", 1)

        if key in MUSIC:
            show_artists(chat_id, key)


# ==========================================
# ЗАПУСК
# ==========================================

print("🎵 Музыкальный бот запущен!")

bot.infinity_polling(skip_pending=True)
