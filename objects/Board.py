#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

import json
import pyxel
import random
from objects.Chef import Chef
from objects.Station import Station
from objects.Dish import Dish
from objects.Recipe import Recipe
from objects.Order import Order

class Board:
    def __init__(self):
        """ Method that creates the board. 
        Additional parameters can be modified through assets/config.json
        """
        with open("objects/assets/config.json", "r") as file: # Read config.json
            self.__config_data = json.load(file)
        with open("objects/assets/resources.json", "r") as file: 
            self.__resources = json.load(file)

        # Load Recipes from config
        self.__recipes = []
        for r in self.__config_data["RECIPES"]:
            self.__recipes.append(Recipe(r["name"], r["short_name"], r["ingredients"], r["equipment"], r["points"], r["time_limit"], r["penalty"]))

        # Define parameters (obtains them from json file)
        self.__screen_title = self.__config_data["SCREEN_TITLE"] # Title for the root window
        self.__width = self.__config_data["SCREEN_W"] # Screen width
        self.__height = self.__config_data["SCREEN_H"] # Screen height
        self.__kitchen_map = self.__config_data["KITCHEN_MAP"] # Kitchen map (11 rows, 12 columns)
        self.__tiles_size = self.__config_data["TILES_SIZE"] # Tile size in pixels (16x16 default)
        self.__bg_color_sprites = self.__config_data["BG_COLOR_SPRITES"] # Self explanatory
        self.__controls = self.__config_data["CHEF_DIRECTIONS"]["controls"] # Controls for each chef
        self.__chef_positions = tuple(self.__config_data["CHEF_POSITIONS"]) # Positions for each chef (upper and lower)
        self.__chef_directions = tuple(self.__config_data["CHEF_DIRECTIONS"]["valid"]) # Valid directions for each chef (upper and lower)
        self.__chef_limits = self.__config_data["CHEF_LIMITS"] # Top and bottom y limits of the floor of each zone
        self.__proximity_action_distance = self.__config_data["PROXIMITY_ACTION_DISTANCE"] # Distance in pixels that a chef must be from a station to be able to interact with it (default 16 pixels)
        self.__ingredients = self.__config_data["INGREDIENTS"] # List of ingredients that can be used in the game  
        self.__choppable_ingredients = self.__config_data["CHOPPABLE_INGREDIENTS"] # Ingredients that must be chopped
        self.__equipment_result_state = self.__config_data["EQUIPMENT_RESULT_STATE"] # State the food has after the Pan or the Blender
        self.__is_surface_station = self.__config_data["IS_SURFACE_STATION"] # List of stations that can hold a dish (Board, Pan, Blender, Pass, Counter)

        # Fixed values of the game (constants)
        self.__fps = self.__config_data["FPS"] # Frames per second (Pyxel default is 30)
        self.__service_time = self.__config_data["SERVICE_TIME"] # Duration of a service in seconds
        self.__first_order_delay = self.__config_data["FIRST_ORDER_DELAY"] # Seconds before the first order appears
        self.__max_orders_waiting = self.__config_data["MAX_ORDERS_WAITING"] # Maximum orders waiting at once
        self.__first_level_orders = self.__config_data["FIRST_LEVEL_ORDERS"] # Orders in the first level
        self.__max_failures = self.__config_data["MAX_FAILURES"] # Failures that end the game

        # Values that change during the game. Score and failures are kept between levels.
        self.__score = self.__config_data["STARTING_SCORE"]
        self.__failures = self.__config_data["STARTING_FAILURES"]
        self.__level = 1
        self.__game_over = False
        self.__service_over = False # True while the game is stopped between two services
        self.__service_frames = 0 # Frames played in the current service
        self.__active_orders = [] # Orders waiting to be served
        self.__orders_to_spawn = self.__first_level_orders # Orders of the current level
        self.__orders_spawned = 0 # Orders that already appeared in this level
        self.__next_order_frame = self.__first_order_delay * self.__fps # Frame when the next order appears

        self.__stations = [] # List of Station objects, that will be created based on the kitchen_map. 
        self.create_stations()

        # These cannot be in the json file, because json stores them as strings, and we need the pyxel.KEY_ constants.
        self.__pyxel_keys = {
            "KEY_A": pyxel.KEY_A,
            "KEY_D": pyxel.KEY_D,
            "KEY_W": pyxel.KEY_W,
            "KEY_S": pyxel.KEY_S,
            "KEY_LEFT": pyxel.KEY_LEFT,
            "KEY_RIGHT": pyxel.KEY_RIGHT,
            "KEY_UP": pyxel.KEY_UP,
            "KEY_DOWN": pyxel.KEY_DOWN,
            "KEY_RSHIFT": pyxel.KEY_RSHIFT,
            "KEY_LSHIFT": pyxel.KEY_LSHIFT,
        }

        # Image parameters to draw later:
        # The lists in json file is in format: [bank, row, column, width, height]
        self.__scenery_images = self.__resources["SCENERY_IMAGES"] # Scenery images in format. 
        self.__chef_images = self.__resources["CHEF_IMAGES"] # Chef images in format.
        self.__ingredient_images = self.__resources["INGREDIENT_IMAGES"]

        # Create the chefs. One up, one down. We spawn them each in their zone
        self.__chef1_start = (self.width // 4, self.height // 3)
        self.__chef2_start = (self.width * 3 // 4, self.height * 3 // 4)
        self.__chef1 = Chef(self.__chef1_start[0], self.__chef1_start[1], "upper", self)
        self.__chef2 = Chef(self.__chef2_start[0], self.__chef2_start[1], "lower", self)

        # Initialize pyxel
        pyxel.init(self.width, self.height, title=self.screen_title, display_scale=4)
        # Loading the pyxres file with the images
        pyxel.load("assets/resources.pyxres")
        # Running the game, this will call the update and draw methods every frame (30fps)
        pyxel.run(self.update, self.draw)

    # ---- PROPERTIES ----

    @property
    def recipes(self) -> list:
        return self.__recipes
    
    @property
    def screen_title(self) -> int:
        return self.__screen_title
    
    @property
    def width(self) -> int:
        return self.__width

    @property
    def height(self) -> int:
        return self.__height
    
    @property
    def kitchen_map(self) -> list:
        return self.__kitchen_map

    @property
    def tiles_size(self) -> int:
        return self.__tiles_size

    @property
    def bg_color_sprites(self) -> int:
        return self.__bg_color_sprites

    @property
    def scenery_images(self) -> dict:
        return self.__scenery_images

    @property
    def chef_images(self) -> dict:
        return self.__chef_images

    @property
    def ingredient_images(self) -> dict:
        return self.__ingredient_images

    @property
    def chef_positions(self) -> tuple:
        return self.__chef_positions

    @property
    def chef_directions(self) -> tuple:
        return self.__chef_directions

    @property
    def proximity_action_distance(self) -> int:
        return self.__proximity_action_distance

    @property
    def ingredients(self) -> list:
        return self.__ingredients

    @property
    def is_surface_station(self) -> list:
        return self.__is_surface_station

    @property
    def choppable_ingredients(self) -> list:
        return self.__choppable_ingredients

    @property
    def equipment_result_state(self) -> dict:
        return self.__equipment_result_state

    @property
    def chef_limits(self) -> dict:
        return self.__chef_limits

    @property
    def time_left(self) -> int:
        """Seconds left in the current service."""
        return self.__service_time - self.__service_frames // self.__fps

    
    # ---- METHODS ----
    def create_stations(self):
        """ Reads the kitchen map and creates a Station object for every
        tile that is a station. They are stored in self.__stations."""
        stations_char = self.__config_data["STATIONS_CHAR"]
        stations_kind = self.__config_data["STATIONS_KIND"]
        for row in range(len(self.kitchen_map)): # Iterate through the rows of the kitchen map
            for column in range(len(self.kitchen_map[row])): # Iterate through the 12 columns of the kitchen map
                pos = self.kitchen_map[row][column] 
                if pos in stations_char: # If the position is a station, create a Station object
                    x = column * self.tiles_size # Convert column to screen x-coordinate.
                    y = row * self.tiles_size # Convert row to screen y-coordinate.
                    kind = stations_kind[stations_char.index(pos)] # The kind is in the same position as the char
                    self.__stations.append(Station(x, y, kind, None))

    def update(self):
        """Pyxel method that gets executed in every iteration of
        the game (30fps). It contains the logic to exit the program,
        the service timer, the orders and the movement of the chefs."""
        # To exit 
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()

        if self.__game_over:
            return  # The game is stopped, nothing else changes

        if self.__service_over:
            # The game is stopped between services. ENTER starts the next level.
            if pyxel.btnp(pyxel.KEY_RETURN):
                self.start_next_level()
            return

        self.update_service_timer()
        self.spawn_orders()
        self.move_chefs()

    def update_service_timer(self):
        """ Counts one frame of the service. Every second it updates the orders,
        and when the time runs out it stops the service."""
        self.__service_frames += 1
        # A second has passed every time the frames are a multiple of the fps
        if self.__service_frames % self.__fps == 0:
            self.update_orders()
            if self.time_left <= 0:
                self.__service_over = True
                print("SERVICE ENDED! Press ENTER to start the next level")

    def update_orders(self):
        """ Takes one second from every waiting order. An order that runs out of
        time is lost: it is removed, the penalty is applied and a failure is added."""
        lost_orders = []
        for order in self.__active_orders:
            is_alive = order.update()
            if not is_alive:
                lost_orders.append(order)

        # We remove them after the loop, because we cannot remove from a list while we go through it
        for order in lost_orders:
            self.__active_orders.remove(order)
            self.__score = max(0, self.__score - order.recipe.penalty) # The score never goes below zero
            print(f"Order for {order.recipe.name} failed!")
            self.add_failure()

    def add_failure(self):
        """ Adds a failure. With 3 failures the game is over."""
        self.__failures += 1
        if self.__failures >= self.__max_failures:
            self.__game_over = True

    def spawn_orders(self):
        """ Creates a new order with a random recipe when it is time for it.
        The orders of a level are spread evenly over the service, the first one
        appears 3 seconds after the start, and there can be at most 3 waiting.
        If there are already 3 waiting, the next one appears when there is room."""
        if self.__orders_spawned >= self.__orders_to_spawn:
            return # All the orders of this level already appeared
        if self.__service_frames < self.__next_order_frame:
            return # It is not time yet
        if len(self.__active_orders) >= self.__max_orders_waiting:
            return # No room, we will try again next frame

        random_recipe = random.choice(self.recipes)
        self.__active_orders.append(Order(random_recipe))
        self.__orders_spawned += 1
        print(f"New order ({self.__orders_spawned}/{self.__orders_to_spawn}): {random_recipe.name}")

        # Frames between two orders: the service (after the first delay) divided by the number of orders
        first_frame = self.__first_order_delay * self.__fps
        interval = (self.__service_time * self.__fps - first_frame) // self.__orders_to_spawn
        self.__next_order_frame = first_frame + self.__orders_spawned * interval

    def start_next_level(self):
        """ Cleans up the kitchen and starts a new service with one more order.
        The score and the failures are kept."""
        self.__level += 1
        self.__orders_to_spawn = self.__first_level_orders + self.__level - 1 # Level 2 = 5 orders, level 3 = 6...
        self.__orders_spawned = 0
        self.__service_frames = 0
        self.__next_order_frame = self.__first_order_delay * self.__fps
        self.__active_orders = []

        # Remove every dish from the stations
        for station in self.__stations:
            station.content = None

        # Chefs back to their starting place with empty hands
        self.__chef1.reset(self.__chef1_start[0], self.__chef1_start[1])
        self.__chef2.reset(self.__chef2_start[0], self.__chef2_start[1])
        self.__service_over = False
        print(f"LEVEL {self.__level} STARTS with {self.__orders_to_spawn} orders")

    def move_chefs(self):
        """ Moves both chefs with their keys and calls their action when the action key is pressed."""
        # Check each direction independently so chefs can move diagonally.
        for chef in (self.__chef1, self.__chef2):
            chef_controls = self.__controls[chef.location]
            horizontal_direction = None
            vertical_direction = None
            # Check if the movement keys are pressed for each chef
            for direction, key_name in chef_controls["movement"].items():
                if pyxel.btn(self.__pyxel_keys[key_name]):
                    chef.move(direction) # Move the chef in the direction if the key is pressed
                    if direction == "left" or direction == "right":
                        horizontal_direction = direction
                    elif direction == "up" or direction == "down":
                        vertical_direction = direction

            # If both horizontal and vertical directions are pressed, the chef looks diagonally.
            if horizontal_direction is not None and vertical_direction is not None:
                chef.direction = horizontal_direction + "-" + vertical_direction

            # btnp detects just one press. If the action key is pressed, the chef acts.
            if pyxel.btnp(self.__pyxel_keys[chef_controls["action"]]):
                chef.act()

    def draw(self):
        """Pyxel method that also gets executed in every iteration of
        the game (30fps). This is dedicated to draw everything needed on screen.
        """
        pyxel.cls(0) # Erasing previous frame
        self.draw_kitchen()
        self.draw_orders()
        self.draw_stats()
        self.draw_stations()
        self.draw_chefs()
        # Messages go last so nothing is drawn on top of them
        if self.__game_over:
            self.draw_message("GAME OVER", "Press Q to quit", 8)
        elif self.__service_over:
            self.draw_message("SERVICE OVER", "ENTER: next level", 10)

    def draw_kitchen(self):
        """ Draws every tile of the kitchen map."""
        for row in range(len(self.kitchen_map)): # row is the vertical position in the map
            for column in range(len(self.kitchen_map[row])): # column is the horizontal position
                pos = self.kitchen_map[row][column]  # Character at this map position
                x = column * self.tiles_size  # Convert column to screen x-coordinate.
                y = row * self.tiles_size # Convert row to screen y-coordinate.
                pyxel.blt(x, y, *self.scenery_images[pos], colkey=self.bg_color_sprites)  # Draw the matching tile.

    def draw_orders(self):
        """ Draws the tickets of the waiting orders on the left of the service board.
        Each ticket shows the name of the dish, its ingredients and its time left."""
        order_x = 5
        for i in range(self.__max_orders_waiting):
            # Draw a "ticket" background for each order slot
            pyxel.rect(order_x, 2, 40, 28, 1)       # Dark blue background
            pyxel.rectb(order_x, 2, 40, 28, 7)      # White border

            # If there is an order in this slot, draw it
            if i < len(self.__active_orders):
                order = self.__active_orders[i]
                pyxel.text(order_x + 3, 5, order.recipe.short_name, 7)
                self.draw_ticket_ingredients(order.recipe, order_x + 3, 12)
                pyxel.text(order_x + 3, 22, "T: " + str(order.time_left), 10) # Color 10 is yellow

            order_x += 45 # Move to the next slot

    def draw_ticket_ingredients(self, recipe: "Recipe", x: int, y: int):
        """ Draws small (8x8) icons of the ingredients of a recipe in a ticket.
        :param recipe: the Recipe of the order
        :param x: x position of the first icon
        :param y: y position of the icons
        """
        for name in recipe.ingredients:
            # The ticket shows the ingredient as the recipe needs it (chopped or raw)
            if name in self.__choppable_ingredients:
                image = self.__ingredient_images[name]["chopped"]
            else:
                image = self.__ingredient_images[name]["raw"]
            # With scale 0.5 Pyxel shrinks the 16x16 image around its center,
            # so we move it 4 pixels left and up to place the 8x8 icon at (x, y)
            pyxel.blt(x - 4, y - 4, *image, colkey=self.bg_color_sprites, scale=0.5)
            x += 11

    def draw_stats(self):
        """ Draws the timer, score, failures and level on the right of the service board."""
        pyxel.text(145, 2, "TIME: " + str(self.time_left), 7)
        pyxel.text(145, 9, "SCORE: " + str(self.__score), 7)
        pyxel.text(145, 16, "FAILS: " + str(self.__failures), 7)
        pyxel.text(145, 23, "LEVEL: " + str(self.__level), 7)

    def draw_stations(self):
        """ Draws the dishes that are on the stations."""
        for station in self.__stations:
            if isinstance(station.content, Dish):
                self.draw_dish(station.content, station.col, station.row)

    def draw_chefs(self):
        """ Draws both chefs and the dish they are carrying."""
        for chef in (self.__chef1, self.__chef2):
            pyxel.blt(chef.x, chef.y, *chef.image, colkey=self.bg_color_sprites) # * unpacks the sprite tuple
            if isinstance(chef.carried_item, Dish):
                # The dish is drawn to the right-down of the chef
                self.draw_dish(chef.carried_item, chef.x + 12, chef.y + 4)

    def draw_dish(self, dish: Dish, x: int, y: int):
        """ Draws a dish and, on top of it, its last ingredient.
        :param dish: the Dish to draw
        :param x: x position in pixels
        :param y: y position in pixels
        """
        pyxel.blt(x, y, *self.__scenery_images["dish"], colkey=self.bg_color_sprites)
        if not dish.is_empty():
            last_ingredient = dish.ingredients[-1]
            pyxel.blt(x, y, *last_ingredient.image, colkey=self.bg_color_sprites)

    def draw_message(self, title: str, line: str, color: int):
        """ Draws a box in the middle of the screen with a title, the score and a line of help.
        :param title: big message ("GAME OVER", "SERVICE OVER")
        :param line: help text shown under the score
        :param color: color of the title
        """
        pyxel.rect(30, 70, 132, 40, 0)       # Black background
        pyxel.rectb(30, 70, 132, 40, 7)      # White border
        pyxel.text(96 - len(title) * 2, 76, title, color) # Each letter is 4 pixels wide, so this centers it
        score_text = "SCORE: " + str(self.__score)
        pyxel.text(96 - len(score_text) * 2, 88, score_text, 7)
        pyxel.text(96 - len(line) * 2, 100, line, 7)

    def get_station(self, col: int, row: int):
        """ This method returns the station object that is in the given col and row."""
        for station in self.__stations:
            if station.col == col and station.row == row: # If the station is in the given col and row, return it.
                return station
        return None # return none if there is no station in the given col and row
            
    def serve_dish(self, dish: Dish):
        """ Called when a chef hands in a full dish at the delivery counter.
        If it matches a waiting order, the order is completed and the points are added.
        If not, a failure is added. In both cases the dish disappears.
        :param dish: the Dish handed in
        """
        if dish.recipe is not None:
            # Look for a waiting order of that recipe
            for order in self.__active_orders:
                if order.recipe.name == dish.recipe:
                    self.__active_orders.remove(order)
                    self.__score += order.recipe.points
                    print(f"Order completed! +{order.recipe.points} points.")
                    return # Done, we do not need to look at the other orders

        # If we get here, the dish completes no order
        print("That dish completes no order!")
        self.add_failure()

    def bin_dish(self, dish: Dish):
        """ Called when a chef uses the Bin. The food is lost, the dish is kept.
        Binning is never a failure.
        :param dish: the Dish to empty
        """
        dish.empty()
        print("Dish emptied in the bin.")
