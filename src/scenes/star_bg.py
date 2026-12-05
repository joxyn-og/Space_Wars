import math
import random

import arcade

from src import settings as se


class Stars(arcade.SpriteCircle):
    """Each instance of this class represents a single star
    based on drawing filled circles"""
    
    def __init__(self, size, speed, drift, center_x: float = 0, center_y: float = 0):
        super().__init__(size, arcade.color.YELLOW, center_x=center_x, center_y=center_y)
        self.speed = speed
        self.drift = drift

    def reset_pos(self):
        #Reset star to random position above the screen
        self.position = (random.randrange(se.SCREEN_WIDTH),
        random.randrange(se.SCREEN_HEIGHT, se.SCREEN_HEIGHT + 100),
        )
    
    def update(self, delta_time: float = 1 / 60) -> None:
        self.center_y -= self.speed * delta_time

        #check if star has fallen below screen
        if self.center_y < 0:
            self.reset_pos()

        #some math to make the snow flakes move side to side
        self.center_x += self.speed * math.cos(self.drift) * delta_time
        self.drift += 1 * delta_time

