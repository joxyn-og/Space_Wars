"""Top-level game window and scene management."""
import arcade

from space_wars.scenes.game_view import GameView


class SpaceWarsGame(arcade.Window):
    def __init__(self):
        super().__init__(1280, 720, "Space Wars")
        self.background_color = arcade.color.BLACK
        self.show_view(GameView())

