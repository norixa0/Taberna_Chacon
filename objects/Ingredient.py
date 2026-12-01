#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

class Ingredient:
    def __init__(self, name: str, state: str = "raw", images: dict = None):
        self.name = name
        self.state = state
        self.__images = images

    @property
    def name(self) -> str:
        return self.__name

    @property
    def state(self) -> str:
        return self.__state

    @property
    def image(self) -> tuple:
        if self.__images is None:
            raise ValueError("Ingredient images must be provided by the board")
        ingredient_images = self.__images.get(self.name)
        if ingredient_images is None:
            raise ValueError(f"No image configured for ingredient: {self.name}")
        return tuple(ingredient_images.get(self.state, ingredient_images["raw"]))

    @name.setter
    def name(self, value: str):
        # ... (keep your existing validation) ...
        self.__name = value.lower()

    @state.setter
    def state(self, value: str):
        if value not in ("raw", "chopped", "blended", "cooked"):
            raise ValueError("Invalid ingredient state")
        self.__state = value
