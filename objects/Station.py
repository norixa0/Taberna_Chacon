#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

class Station:
    def __init__(self, col: int, row: int, kind: str, content: object = None):
        """ Creates a station of the kitchen. It can hold one element at a time.
        :param col: x position in pixels
        :param row: y position in pixels
        :param kind: kind of station ("Board", "Pan", "Pass", "Onion", ...)
        :param content: what is on the station (a Dish or None)
        """
        self.col = col
        self.row = row
        self.kind = kind
        self.content = content

    # ---- PROPERTIES ----
    @property
    def col(self) -> int:
        return self.__col

    @property
    def row(self) -> int:
        return self.__row

    @property
    def kind(self) -> str:
        return self.__kind

    @property
    def content(self) -> object:
        return self.__content

    # ---- SETTERS ----
    @col.setter
    def col(self, col: int):
        if not isinstance(col, int):
            raise TypeError("Col must be an integer")
        if col < 0:
            raise ValueError("Col must be a non-negative number")
        self.__col = col

    @row.setter
    def row(self, row: int):
        if not isinstance(row, int):
            raise TypeError("Row must be an integer")
        if row < 0:
            raise ValueError("Row must be a non-negative integer")
        self.__row = row

    @kind.setter
    def kind(self, kind: str):
        if not isinstance(kind, str):
            raise TypeError("Kind must be a string")
        if kind.strip() == "":
            raise ValueError("Kind cannot be an empty string")
        self.__kind = kind

    @content.setter
    def content(self, content: object):
        if not isinstance(content, (type(None), object)):
            raise TypeError("Content must be an object or None")
        self.__content = content

    # ---- METHODS ----
    def process(self, recipes: list, choppable: list, result_states: dict):
        """ Does the job of the station with the dish it holds:
        a chopping board chops, and a piece of equipment (Pan or Blender) cooks or blends.
        Other stations (pass, counter) do nothing.
        :param recipes: list of Recipe objects of the game
        :param choppable: list with the names of the ingredients that can be chopped
        :param result_states: dict with the state each equipment leaves the food in
        """
        dish = self.content
        if dish is None:
            return

        if self.kind == "Board":
            self.chop(dish, choppable)
        elif self.kind in result_states:
            self.cook(dish, recipes, choppable, result_states[self.kind])

    def chop(self, dish: "Dish", choppable: list):
        """ Chops every raw ingredient of the dish that can be chopped.
        :param dish: the Dish on the chopping board
        :param choppable: list with the names of the ingredients that can be chopped
        """
        for ingredient in dish.ingredients:
            if ingredient.name in choppable and ingredient.state == "raw":
                ingredient.state = "chopped"
        print("Ingredients chopped!")

    def cook(self, dish: "Dish", recipes: list, choppable: list, result_state: str):
        """ Cooks (Pan) or blends (Blender) everything in the dish.
        If the ingredients form a recipe of this equipment, the dish becomes that recipe.
        If not, the food is still cooked or blended and is no good for any recipe.
        :param dish: the Dish in the equipment
        :param recipes: list of Recipe objects of the game
        :param choppable: list with the names of the ingredients that can be chopped
        :param result_state: "cooked" or "blended"
        """
        if dish.is_empty() or dish.recipe is not None:
            return # Nothing to cook, or it is already a finished recipe

        # Look for the recipe before changing the states, because recipes need chopped/raw ingredients
        found_recipe = None
        for recipe in recipes:
            if recipe.matches(dish.ingredients, self.kind, choppable):
                found_recipe = recipe

        # The equipment always does its job
        for ingredient in dish.ingredients:
            ingredient.state = result_state

        if found_recipe is not None:
            dish.recipe = found_recipe.name
            print(f"Cooked {found_recipe.name}!")
        else:
            print("Those ingredients are not a recipe, they are ruined")
