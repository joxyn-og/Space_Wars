"""Main Application Class"""
import math
import random

import arcade

from src import settings as se
from src.entities import player as pl
from src.scenes import star_bg as star


class GameView(arcade.View):
    def __init__(self):
        super().__init__()

        #Varibles that hold sprite lists
        self.stars_list = arcade.SpriteList()
        self.player_list = None
        self.player_sprite = None

        #track the current state of what key is pressed
        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False

        #sset up the background
        self.background_color = (26, 26, 26)
    
    def setup(self):
        """Set up the game and initialize th varibles"""
        #sprite lists
        self.player_list = arcade.SpriteList()

        #set up the player
        self.player_sprite = pl.Player("assets/images/su-1space_ranger.png", se.SPRITE_SCALING)
        self.player_sprite.center_x = 50
        self.player_sprite.center_y = 50
        self.player_list.append(self.player_sprite)

    def start_starfall(self):
        """
        sets up star fall and initialize varibles that
        work as stars in the background like outer space
        """
        for i in range(se.STAR_COUNT):
            #create star instance
            star_ = star.Stars(
                size=random.randrange(1, 4),
                speed=random.randrange(20, 40),
                drift=random.uniform(math.pi, math.pi * 2),
                #randomly postion star
                center_x=random.randrange(se.SCREEN_WIDTH),
                center_y=random.randrange(se.SCREEN_HEIGHT + 200),
            )
            #add star to star list
            self.stars_list.append(star_)

    def on_draw(self):
        """Render things on the screen"""
        self.clear()
        self.player_list.draw()
        self.stars_list.draw()

    def on_update(self, delta_time):
        """all the logic to move, and the game logic goes here"""
        #call update on all the stars
        self.stars_list.update(delta_time)
