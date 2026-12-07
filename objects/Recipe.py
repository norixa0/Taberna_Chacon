#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

class Recipe:
    def __init__(self, name: str, ingredients: list, equipment: str, points: int, time_limit: int, penalty: int):
        self.name = name
        self.ingredients = ingredients
        self.equipment = equipment
        self.points = points
        self.time_limit = time_limit
        self.penalty = penalty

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

    @property
    def points(self) -> int:
        return self.__points

    @property
    def time_limit(self) -> int:
        return self.__time_limit

    @property
    def penalty(self) -> int:
        return self.__penalty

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

    @points.setter
    def points(self, points: int):
        if not isinstance(points, int):
            raise TypeError("Points must be an integer")
        self.__points = points

    @time_limit.setter
    def time_limit(self, time_limit: int):
        if not isinstance(time_limit, int):
            raise TypeError("Time limit must be an integer")
        self.__time_limit = time_limit

    @penalty.setter
    def penalty(self, penalty: int):
        if not isinstance(penalty, int):
            raise TypeError("Penalty must be an integer")
        self.__penalty = penalty