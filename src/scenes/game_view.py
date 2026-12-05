"""Main Application Class"""
import math
import random

import arcade

from src import settings as se
from src.scenes import star_bg as star


class GameView(arcade.View):
    def __init__(self):
        super().__init__()

        self.stars_list = arcade.SpriteList()


        self.background_color = (26, 26, 26)

    def start_starfall(self):
        """set up star fall and initialize varibles"""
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
        self.stars_list.draw()

    def on_update(self, delta_time):
        """all the logic to move, and the game logic goes here"""
        #call update on all the stars
        self.stars_list.update(delta_time)
