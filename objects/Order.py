#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

class Order:
    def __init__(self, recipe: "Recipe"):
        self.recipe = recipe
        self.time_left = recipe.time_limit # starts at max time

    # ---- PROPERTIES ----
    @property
    def recipe(self) -> "Recipe":
        return self.__recipe

    @property
    def time_left(self) -> int:
        return self.__time_left

    # ---- SETTERS ----
    @recipe.setter
    def recipe(self, recipe: "Recipe"):
        self.__recipe = recipe

    @time_left.setter
    def time_left(self, time_left: int):
        if not isinstance(time_left, int):
            raise TypeError("Time left must be an integer")
        self.__time_left = time_left

    # ---- METHODS ----
    def update(self) -> bool:
        """Decreases time. Returns True if the order is still alive, False if it ran out."""
        self.time_left -= 1
        return self.time_left > 0