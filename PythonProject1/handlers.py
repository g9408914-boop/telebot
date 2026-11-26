import random

CLASSES = {
    "Warrior": {"hp": (110, 140), "attack": (10, 16)},
    "Mag": {"hp": (70, 90), "attack": (16, 24)},
    "Archer": {"hp": (80, 110), "attack": (20, 30)},
}

MONSTERS = [
    {"name": "Гоблін", "hp": 45, "attack": 10},
    {"name": "Скелет-воїн", "hp": 65, "attack": 14},
    {"name": "Темний дракон", "hp": 100, "attack": 22},
]


def start_text(first_name: str) -> str:
    name = (first_name or "друже").strip() or "друже"
    return (
        f"🏰 Привіт, {name}! Ласкаво просимо до Dungeon Code Bot!\n\n"
        "Тут ти можеш створити героя (Warrior, Mag або Archer), битися з монстрами та лікуватися.\n"
        "Натисни кнопку в меню або введи /help."
    )


def help_text() -> str:
    return (
        "📜 Мої команди:\n"
        "/start — почати гру\n"
        "/help — список команд\n"
        "/create — створити нового героя\n"
        "/hero — картка героя та інвентар\n"
        "/fight — бій з випадковим монстром\n"
        "/heal — випити зілля лікування (+35 HP)"
    )


def create_hero(name: str, hero_class: str) -> dict:
    if hero_class not in CLASSES:
        raise ValueError(f"Невідомий клас: {hero_class}")

    stats = CLASSES[hero_class]
    max_hp = random.randint(*stats["hp"])
    return {
        "name": (name or "").strip() or "Безіменний",
        "class": hero_class,
        "hp": max_hp,
        "max_hp": max_hp,
        "attack": random.randint(*stats["attack"]),
        "potions": 2,
        "wins": 0,
    }


def hero_card_text(hero: dict) -> str:
    return (
        f"🪪 Картка героя:\n"
        f"Ім'я: {hero['name']}\n"
        f"Клас: {hero['class']}\n"
        f"❤️ Здоров'я: {hero['hp']} / {hero['max_hp']}\n"
        f"⚔️ Атака: {hero['attack']}\n"
        f"🧪 Зілля лікування: {hero['potions']} шт.\n"
        f"🏆 Перемог: {hero['wins']}"
    )


def fight_monster(hero: dict) -> str:
    if hero["hp"] <= 0:
        return "💀 Твій герой загинув! Створи нового командою /create."

    monster = random.choice(MONSTERS).copy()
    log = [f"⚔️ На тебе напав {monster['name']} (HP: {monster['hp']}, Атака: {monster['attack']})!"]

    while hero["hp"] > 0 and monster["hp"] > 0:
        monster["hp"] -= hero["attack"]
        if monster["hp"] <= 0:
            hero["wins"] += 1
            if random.random() < 0.5:
                hero["potions"] += 1
                log.append(f"🏆 Перемога! Залишилось HP: {hero['hp']}. Ти знайшов зілля лікування! 🧪")
            else:
                log.append(f"🏆 Перемога! Залишилось HP: {hero['hp']}.")
            return "\n".join(log)

        hero["hp"] = max(0, hero["hp"] - monster["attack"])

    log.append(f"💀 {monster['name']} виявився сильнішим. Твій герой загинув. Натисни /create, щоб почати знову.")
    return "\n".join(log)


def heal_hero(hero: dict) -> str:
    if hero["hp"] <= 0:
        return "💀 Мертвого героя не вилікувати. Створи нового: /create"
    if hero["potions"] <= 0:
        return "🧪 Зілля закінчилися! Перемагай монстрів, щоб знайти нові."
    if hero["hp"] == hero["max_hp"]:
        return "❤️ У тебе вже повне здоров'я!"

    heal_amount = 35
    hero["potions"] -= 1
    hero["hp"] = min(hero["max_hp"], hero["hp"] + heal_amount)
    return f"✨ Ти випив зілля (+{heal_amount} HP). Здоров'я: {hero['hp']}/{hero['max_hp']}. Зіль залишилось: {hero['potions']}."
