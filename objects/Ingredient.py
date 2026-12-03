#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

class Ingredient:
    def __init__(self, name: str, board: "Board", state: str = "raw"):
        self.__board = board
        self.__images = board.ingredient_images
        self.name = name
        self.state = state

    @property
    def name(self) -> str:
        return self.__name

    @property
    def state(self) -> str:
        return self.__state

    @property
    def images(self) -> dict:
        return self.__images

    @property
    def board(self) -> "Board":
        return self.__board

    @property
    def image(self) -> tuple:
        if self.__images is None:
            raise ValueError("Ingredient images must be provided by the board")
        ingredient_images = self.__images[self.name]
        if ingredient_images is None:
            raise ValueError(f"No image configured for ingredient: {self.name}")
        return tuple(ingredient_images.get(self.state, ingredient_images["raw"]))

    @name.setter
    def name(self, value: str):
        if value not in self.__images:
            raise ValueError(f"Unknown ingredient: {value}")
        self.__name = value

    @state.setter
    def state(self, value: str):
        if value not in ("raw", "chopped", "blended", "cooked"):
            raise ValueError("Invalid ingredient state")
        self.__state = value
