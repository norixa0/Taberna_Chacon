#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

class Recipe:
    def __init__(self, name: str, short_name: str, ingredients: list, equipment: str, points: int, time_limit: int, penalty: int):
        """ Creates a recipe: an exact list of ingredient names plus the
        equipment (Pan or Blender) where it is made.
        :param name: full name of the recipe
        :param short_name: short name that fits on an order ticket
        :param ingredients: list with the names of the ingredients
        :param equipment: "Pan" or "Blender"
        :param points: points won when the order is served
        :param time_limit: seconds the order waits before it is lost
        :param penalty: points lost when the order runs out of time
        """
        self.name = name
        self.short_name = short_name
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
    def short_name(self) -> str:
        return self.__short_name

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

    @short_name.setter
    def short_name(self, short_name: str):
        if not isinstance(short_name, str):
            raise TypeError("Short name must be a string")
        self.__short_name = short_name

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

    # ---- METHODS ----
    def matches(self, ingredients: list, equipment: str, choppable: list) -> bool:
        """ Checks if a list of Ingredient objects makes this recipe in the given equipment.
        Every ingredient that can be chopped must be chopped, and the others must be raw.
        Nothing can be missing or extra, but the order does not matter.
        :param ingredients: list of Ingredient objects (the content of a dish)
        :param equipment: kind of the station where the dish is ("Pan" or "Blender")
        :param choppable: list with the names of the ingredients that can be chopped
        :return: True if the ingredients make this recipe, False otherwise
        """
        if equipment != self.equipment:
            return False
        if len(ingredients) != len(self.ingredients):
            return False # Something is missing or extra

        # Copy of the recipe ingredient names. We remove each one when we find it in the dish.
        names_left = []
        for name in self.ingredients:
            names_left.append(name)

        for ingredient in ingredients:
            if ingredient.name not in names_left:
                return False # This ingredient is not in the recipe (or it is repeated)
            names_left.remove(ingredient.name)

            # Check the state of the ingredient
            if ingredient.name in choppable:
                needed_state = "chopped"
            else:
                needed_state = "raw"
            if ingredient.state != needed_state:
                return False

        return True
