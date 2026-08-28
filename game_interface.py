def show_player_status(player):
    """Показує статус гравця з розділювачем та емодзі."""
    hp = player["HP"]
    print("\n" + "=" * 50)
    print(f"🧙 Гравець: HP = {hp} ❤️")
    print("=" * 50)


def show_monster_status(monster):
    """Показує статус монстра з розділювачем та емодзі."""
    hp = monster["HP"]
    print("=" * 50)
    print(f"👾 Монстр: HP = {hp} 💢")
    print("=" * 50)


def show_menu():
    """Показує меню з емодзі, повертає вибір (1-4)."""
    print("\n" + "=" * 50)
    print("⚔️  ОБЕРІТЬ ДІЮ:")
    print("  1 – Атакувати 🗡️")
    print("  2 – Захищатися 🛡️")
    print("  3 – Вилікуватися 💚")
    print("  4 – Втекти 🏃")
    print("=" * 50)
    choice = input("👉 Ваш вибір: ").strip()
    while choice not in ("1", "2", "3", "4"):
        print("❌ Невірний вибір. Спробуйте ще раз.")
        choice = input("👉 Ваш вибір: ").strip()
    return choice


def show_result(who):
    """Виводить повідомлення від персонажа (або гри) з емодзі."""
    # who може бути player, monster або game
    if "msg" in who and who["msg"]:
        print("\n" + "=" * 50)
        print(f"📢 {who['msg']}")
        print("=" * 50)
