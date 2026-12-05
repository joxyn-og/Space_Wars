import arcade

from src import settings
from src.scenes import game_view


def main():
    """Main Function"""
    window = arcade.Window(settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT, settings.SCREEN_TITLE)

    #Creat and set up the Game VIew
    game = game_view.GameView()
    game.setup()
    game.start_starfall()

    #show the game view on the screen
    window.show_view(game)

    #start the arcade game loopb
    arcade.run()

if __name__ == "__main__":
    main()