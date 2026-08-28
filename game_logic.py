import random

# Глобальні константи
MAX_HP = 100
MIN_HP = 0
MAX_PLAYER_DMG = 20
MAX_MONSTER_DMG = 15
HEAL_VALUE = 10


def reset_game():
    """Встановлює початкові стани гри, гравця та монстра."""
    game = {
        "game_over": False,
        "game_winner": None,
        "msg": ""
    }

    player = {
        "HP": MAX_HP,
        "damage": 0,
        "is_defend": False,
        "is_escape": False,
        "msg": ""
    }

    monster = {
        "HP": MAX_HP,
        "damage": 0,
        "msg": ""
    }

    return game, player, monster


def player_turn(choice, player, monster):
    """Змінює стан гравця та монстра залежно від вибору, формує повідомлення."""
    # Скидаємо тимчасові стани
    player["is_defend"] = False
    player["is_escape"] = False
    player["msg"] = ""

    if choice == "1":  # Атака
        damage = random.randint(1, MAX_PLAYER_DMG)
        monster["HP"] = max(MIN_HP, monster["HP"] - damage)
        player["msg"] = f"⚔️ Ви завдали {damage} шкоди монстру!"
    elif choice == "2":  # Захист
        player["is_defend"] = True
        player["msg"] = "🛡️ Ви приготувалися до захисту."
    elif choice == "3":  # Лікування
        player["HP"] = min(MAX_HP, player["HP"] + HEAL_VALUE)
        player["msg"] = f"💚 Ви відновили {HEAL_VALUE} HP."
    elif choice == "4":  # Втеча
        player["is_escape"] = True
        player["msg"] = "🏃 Ви намагаєтеся втекти!"
    else:
        player["msg"] = "❌ Невідома дія. Спробуйте ще раз."


def monster_turn(player, monster):
    """Змінює стан монстра (атакує), враховує захист гравця, формує повідомлення."""
    if monster["HP"] <= MIN_HP:
        monster["msg"] = "💀 Монстр мертвий."
        return

    damage = random.randint(1, MAX_MONSTER_DMG)

    # Якщо гравець захищається – зменшуємо шкоду вдвічі
    if player["is_defend"]:
        damage = damage // 2
        player["is_defend"] = False  # скидаємо після використання

    player["HP"] = max(MIN_HP, player["HP"] - damage)
    monster["msg"] = f"👾 Монстр атакує на {damage} шкоди!"


def resume_game(game, player, monster):
    """Перевіряє умови завершення гри, змінює стан game та формує підсумкове повідомлення."""
    if player["HP"] <= MIN_HP:
        game["game_over"] = True
        game["game_winner"] = "monster"
        game["msg"] = "💀 Ви були переможені монстром!"
    elif monster["HP"] <= MIN_HP:
        game["game_over"] = True
        game["game_winner"] = "player"
        game["msg"] = "🎉 Ви перемогли монстра!"
    elif player["is_escape"]:
        game["game_over"] = True
        game["game_winner"] = None
        game["msg"] = "🚪 Ви втекли з битви!"
    else:
        game["game_over"] = False
        game["msg"] = ""
