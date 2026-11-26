import telebot
from telebot import types
import handlers
from config import require_token

bot = telebot.TeleBot(require_token())

players = {}


def main_keyboard():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    keyboard.add("🧙‍♂️ Створити героя", "🪪 Картка героя")
    keyboard.add("⚔️ Бій з монстром", "🧪 Випити зілля")
    keyboard.add("📜 Допомога")
    return keyboard


@bot.message_handler(commands=["start"])
def on_start(message):
    name = message.from_user.first_name if message.from_user else None
    bot.send_message(message.chat.id, handlers.start_text(name), reply_markup=main_keyboard())


@bot.message_handler(commands=["help"])
@bot.message_handler(func=lambda m: m.text == "📜 Допомога")
def on_help(message):
    bot.send_message(message.chat.id, handlers.help_text(), reply_markup=main_keyboard())


@bot.message_handler(commands=["create"])
@bot.message_handler(func=lambda m: m.text == "🧙‍♂️ Створити героя")
def on_create(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add("Warrior", "Mag", "Archer")
    msg = bot.send_message(message.chat.id, "Обери клас героя:", reply_markup=markup)
    bot.register_next_step_handler(msg, process_class_step)


def process_class_step(message):
    chosen_class = (message.text or "").strip()
    if chosen_class not in handlers.CLASSES:
        msg = bot.send_message(
            message.chat.id,
            "❌ Такого класу немає! Обери варіант на кнопках: Warrior, Mag або Archer."
        )
        bot.register_next_step_handler(msg, process_class_step)
        return

    msg = bot.send_message(
        message.chat.id,
        f"Ти обрав {chosen_class}! Тепер введи ім'я для свого героя:",
        reply_markup=types.ReplyKeyboardRemove()
    )
    bot.register_next_step_handler(msg, process_name_step, chosen_class)


def process_name_step(message, chosen_class):
    name = (message.text or "").strip()
    if not name or name.startswith("/"):
        msg = bot.send_message(message.chat.id, "❌ Ім'я не може бути порожнім або командою. Введи ім'я:")
        bot.register_next_step_handler(msg, process_name_step, chosen_class)
        return

    hero = handlers.create_hero(name, chosen_class)
    players[message.from_user.id] = hero
    bot.send_message(
        message.chat.id,
        f"✅ Героя створено!\n\n{handlers.hero_card_text(hero)}",
        reply_markup=main_keyboard()
    )


@bot.message_handler(commands=["hero"])
@bot.message_handler(func=lambda m: m.text == "🪪 Картка героя")
def on_hero(message):
    hero = players.get(message.from_user.id)
    if not hero:
        bot.send_message(message.chat.id, "⚠️ У тебе ще немає героя. Натисни /create!", reply_markup=main_keyboard())
        return
    bot.send_message(message.chat.id, handlers.hero_card_text(hero), reply_markup=main_keyboard())


@bot.message_handler(commands=["fight"])
@bot.message_handler(func=lambda m: m.text == "⚔️ Бій з монстром")
def on_fight(message):
    hero = players.get(message.from_user.id)
    if not hero:
        bot.send_message(message.chat.id, "⚠️ Спочатку створи героя командою /create!", reply_markup=main_keyboard())
        return
    bot.send_message(message.chat.id, handlers.fight_monster(hero), reply_markup=main_keyboard())


@bot.message_handler(commands=["heal"])
@bot.message_handler(func=lambda m: m.text == "🧪 Випити зілля")
def on_heal(message):
    hero = players.get(message.from_user.id)
    if not hero:
        bot.send_message(message.chat.id, "⚠️ Спочатку створи героя командою /create!", reply_markup=main_keyboard())
        return
    bot.send_message(message.chat.id, handlers.heal_hero(hero), reply_markup=main_keyboard())


@bot.message_handler(func=lambda message: True)
def on_unknown(message):
    bot.send_message(
        message.chat.id,
        "🤔 Невідома команда. Обери дію на кнопках або введи /help.",
        reply_markup=main_keyboard()
    )


if __name__ == "__main__":
    print("Dungeon Code Bot запущений...")
    bot.infinity_polling()
