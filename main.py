from game_logic import reset_game, player_turn, monster_turn, resume_game, MIN_HP
from game_interface import show_player_status, show_monster_status, show_menu, show_result


def main():
    game, player, monster = reset_game()

    while not game["game_over"]:
        show_player_status(player)
        show_monster_status(monster)
        choice = show_menu()
        player_turn(choice, player, monster)
        show_result(player)

        if monster["HP"] > MIN_HP and not player["is_escape"]:
            monster_turn(player, monster)
            show_result(monster)

        resume_game(game, player, monster)

    # Фінальний результат
    show_result(game)


if __name__ == "__main__":
    main()
