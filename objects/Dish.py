#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

class Dish:
    def __init__(self):
        self.ingredients = []

    # ---- PROPERTIES ----
    @property
    def ingredients(self) -> list:
        return self.__ingredients

    # ---- SETTERS ----
    @ingredients.setter
    def ingredients(self, ingredients: list):
        if not isinstance(ingredients, list):
            raise TypeError("Ingredients must be a list")
        self.__ingredients = ingredients

    # ---- METHODS ----
    def is_empty(self):
        """Return True when the dish contains no ingredients."""
        return len(self.ingredients) == 0

    def add_ingredient(self, ingredient):
        """Add an ingredient to the dish."""
        self.ingredients.append(ingredient)

