#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

class Order:
    def __init__(self, recipe: str, time_left: int):
        self.recipe = recipe
        self.time_left = time_left

    # ---- PROPERTIES ----
    @property
    def recipe(self) -> str:
        return self.__recipe

    @property
    def time_left(self) -> int:
        return self.__time_left

    # ---- SETTERS ----
    @recipe.setter
    def recipe(self, recipe: str):
        if not isinstance(recipe, str):
            raise TypeError("Recipe must be a string")
        self.__recipe = recipe

    @time_left.setter
    def time_left(self, time_left: int):
        if not isinstance(time_left, int):
            raise TypeError("Time left must be an integer")
        self.__time_left = time_left

    # ---- METHODS ----
    def update(self):
        """Decrease the remaining order time by one second."""
        self.time_left -= 1