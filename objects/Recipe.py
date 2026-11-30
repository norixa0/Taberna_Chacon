#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

class Recipe:
    def __init__(self, name: str, ingredients: list, equipment: str):
        self.name = name
        self.ingredients = ingredients
        self.equipment = equipment

    # ---- PROPERTIES ----
    @property
    def name(self) -> str:
        return self.__name

    @property
    def ingredients(self) -> list:
        return self.__ingredients

    @property
    def equipment(self) -> str:
        return self.__equipment

    # ---- SETTERS ----
    @name.setter
    def name(self, name: str):
        if not isinstance(name, str):
            raise TypeError("Name must be a string")
        self.__name = name

    @ingredients.setter
    def ingredients(self, ingredients: list):
        if not isinstance(ingredients, list):
            raise TypeError("Ingredients must be a list")
        for i in ingredients:
            if not isinstance(i, str):
                raise TypeError("Every ingredient must be a string")
        self.__ingredients = ingredients

    @equipment.setter
    def equipment(self, equipment: str):
        if not isinstance(equipment, str):
            raise TypeError("Equipment must be a string")
        self.__equipment = equipment