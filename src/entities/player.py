import arcade

from src import settings as se


class Player(arcade.Sprite):
    """a class to handle the player"""
    def __init__(self, image_path, scale):
        super().__init__(image_path, scale)
        self.player_sprite_list = arcade.SpriteList()
        self.player_speed = 7

        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False
        
    def update(self, delta_time: float = 1/60):
        """Player move ment"""
        #move the player
        self.center_x += self.change_x
        self.center_y += self.change_y

        #check if out of bounds
        if self.left < 0:
            self.left = 0
        elif self.right > se.SCREEN_WIDTH - 1:
            self.right = se.SCREEN_WIDTH - 1
        
        if self.bottom < 0:
            self.bottom = 0
        elif self.top > se.SCREEN_HEIGHT - 1:
            self.top = se.SCREEN_HEIGHT - 1

        