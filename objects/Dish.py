#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

class Dish:
    def __init__(self, board: "Board"):
        """ Creates an empty dish. A dish holds a list of ingredients and,
        when those ingredients were cooked into a recipe, the recipe name.
        :param board: the Board object, used to know the valid recipes
        """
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

    # ---- METHODS ----
    def is_empty(self) -> bool:
        """Return True when the dish contains no ingredients.
        :return: True if the dish is empty, False otherwise.
        """
        return len(self.ingredients) == 0

    def add_ingredient(self, ingredient):
        """Add an ingredient to the dish.
        If the dish already had a finished recipe, it is not that recipe anymore.
        :param ingredient: Ingredient object to add
        """
        self.__ingredients.append(ingredient)
        self.recipe = None # Something was added, so the dish is no longer a finished recipe

    def empty(self):
        """Removes everything from the dish (used by the bin). The dish itself is kept."""
        self.__ingredients.clear()
        self.recipe = None

    def pour_into(self, other_dish: "Dish"):
        """Moves all the ingredients of this dish into another dish.
        This dish ends up empty.
        :param other_dish: the Dish that receives the ingredients
        """
        # If the other dish was empty, it keeps our recipe (for example, moving a finished
        # Gazpacho to a clean dish). If it already had food, the mix is not a recipe.
        if other_dish.is_empty():
            new_recipe = self.recipe
        else:
            new_recipe = None

        for ingredient in self.__ingredients:
            other_dish.add_ingredient(ingredient)
        other_dish.recipe = new_recipe
        self.empty()

    def remove_ingredient(self, ingredient):
        """Remove an ingredient from the dish."""
        if ingredient in self.__ingredients:
            self.__ingredients.remove(ingredient) # only remove if it's in the dish
