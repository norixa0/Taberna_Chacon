#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

class Dish:
    def __init__(self, board: "Board"):
        self.__board = board
        self.__ingredients = []
        self.__recipe = None # Will hold "Gazpacho", "Spanish Omelette", etc.

    # ---- PROPERTIES ----
    @property
    def ingredients(self) -> list:
        return self.__ingredients

    @property
    def recipe(self) -> str:
        return self.__recipe

    @property
    def board(self) -> "Board":
        return self.__board

    # ---- SETTERS ----
    @recipe.setter
    def recipe(self, value: str):
        # If value is not None, check if it's a valid recipe name
        if value is not None:
            valid_names = [] # List of valid recipe names from the board's recipes
            for r in self.board.recipes:
                valid_names.append(r.name)
            if value not in valid_names:
                raise ValueError(f"Unknown recipe: {value}") # If the recipe name is not valid, raise an error
        self.__recipe = value # Set the recipe name (can be None if the dish is not a valid recipe yet)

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

    def remove_ingredient(self, ingredient):
        """Remove an ingredient from the dish."""
        if ingredient in self.__ingredients:
            self.__ingredients.remove(ingredient) # only remove if it's in the dish
