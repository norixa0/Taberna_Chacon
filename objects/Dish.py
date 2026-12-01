#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

class Dish:
    def __init__(self, board: "Board"):
        self.__board = board
        self.__ingredients = []

    # ---- PROPERTIES ----
    @property
    def ingredients(self) -> list:
        return self.__ingredients

    @property
    def board(self) -> "Board":
        return self.__board

    # ---- SETTERS ----
    # @ingredients.setter
    # def ingredients(self, ingredients: list):
    #     if not isinstance(ingredients, list):
    #         raise TypeError("Ingredients must be a list")
    #     if ingredients not in self.board.ingredients and len(ingredients) > 0:
    #         raise ValueError(f"Ingredients must be in the list of available ingredients: {self.board.ingredients}")
    #     self.__ingredients = ingredients

    # ---- METHODS ----
    def is_empty(self) -> bool:
        """Return True when the dish contains no ingredients.
        :return: True if the dish is empty, False otherwise.
        """
        return len(self.ingredients) == 0

    def add_ingredient(self, ingredient):
        """Add an ingredient to the dish."""
        self.__ingredients.append(ingredient) # only add if it's a valid ingredient
        print(f"Added {ingredient.name} to dish, now has {len(self.__ingredients)} ingredients")

    def remove_ingredient(self, ingredient):
        """Remove an ingredient from the dish."""
        if ingredient in self.__ingredients:
            self.__ingredients.remove(ingredient) # only remove if it's in the dish
            print(f"Removed {ingredient.name} from dish, now has {len(self.__ingredients)} ingredients")

