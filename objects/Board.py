#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

import json
import pyxel
import random
from objects.Chef import Chef
from objects.Ingredient import Ingredient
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
            self.__recipes.append(Recipe(r["name"], r["ingredients"], r["equipment"], r["points"], r["time_limit"], r["penalty"]))

        # Define parameters (obtains them from json file)
        self.__screen_title = self.__config_data["SCREEN_TITLE"] # Title for the root window
        self.__width = self.__config_data["SCREEN_W"] # Screen width
        self.__height = self.__config_data["SCREEN_H"] # Screen height
        self.__kitchen_map = self.__config_data["KITCHEN_MAP"] # Kitchen map (9 rows, 12 columns)
        self.__tiles_size = self.__config_data["TILES_SIZE"] # Tile size in pixels (16x16 default)
        self.__bg_color_sprites = self.__config_data["BG_COLOR_SPRITES"] # Self explanatory
        self.__controls = self.__config_data["CHEF_DIRECTIONS"]["controls"] # Controls for each chef
        self.__chef_positions = tuple(self.__config_data["CHEF_POSITIONS"]) # Positions for each chef (upper and lower)
        self.__chef_directions = tuple(self.__config_data["CHEF_DIRECTIONS"]["valid"]) # Valid directions for each chef (upper and lower)
        self.__proximity_action_distance = self.__config_data["PROXIMITY_ACTION_DISTANCE"] # Distance in pixels that a chef must be from a station to be able to interact with it (default 16 pixels)
        self.__ingredients = self.__config_data["INGREDIENTS"] # List of ingredients that can be used in the game  
        self.__is_surface_station = self.__config_data["IS_SURFACE_STATION"] # List of stations that can hold a dish (Board, Pan, Blender, Pass, Counter)
        # Starting values for the game, recommended to not modify them.
        self.__frame_count = self.__config_data["STARTING_FRAME_COUNT"]
        self.__timer = self.__config_data["STARTING_TIMER"]
        self.__score = self.__config_data["STARTING_SCORE"]
        self.__failures = self.__config_data["STARTING_FAILURES"]
        self.__orders = self.__config_data["STARTING_ORDERS"]

        self.__active_orders = []
        self.__order_spawn_timer = 0 # For spawning orders every few seconds
        self.__service_timer = 180 # 3 minutes (in seconds)
        self.__game_over = False

        self.__level = 1
        self.__orders_to_spawn = 4  # Level 1 has 4 orders
        self.__orders_spawned = 0   # Track how many we've spawned this level

        self.__stations = [] # List of Station objects, that will be created based on the kitchen_map. 

        for row in range(len(self.kitchen_map)): # Iterate through the 9 rows of the kitchen map
            for column in range(len(self.kitchen_map[row])): # Iterate through the 12 columns of the kitchen map
                pos = self.kitchen_map[row][column] 
                x = column * self.tiles_size # Convert column to screen x-coordinate.
                y = row * self.tiles_size # Convert row to screen y-coordinate.
                if pos in self.__config_data["STATIONS_CHAR"]: # If the position can hold a station, create a Station object and append it to the stations list.
                    station_position = 0
                    for station_char in self.__config_data["STATIONS_CHAR"]: # Iterate through the station characters to find the kind of station that corresponds to the character in the kitchen map. 
                        if station_char == pos:
                            kind = self.__config_data["STATIONS_KIND"][station_position] # Get the kind of station that corresponds to the character in the kitchen map.
                        station_position += 1
                    station = Station(x, y, kind, None) # Create a Station object with the x, y coordinates, kind and no content (None)
                    self.__stations.append(station) # Append the station to the stations list.
        
        for x in self.__stations:
            print(x.kind)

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
        self.__chef1 = Chef(self.width // 4, self.height // 3, "upper", self)
        self.__chef2 = Chef(self.width * 3 // 4, self.height * 3 // 4, "lower", self)

        # List of ingredients, assign them an object and append them to self.ingredients.
        # self.ingredients = []
        # for ingredient in self.__ingredients:
        #     ingr = Ingredient(ingredient)
        #     self.ingredients.append(ingr)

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

    
    # ---- METHODS ----
    def update(self):
        """Pyxel method that gets executed in every iteration of
        the game (30fps). It contains the logic to exit the
        program if Q key is pressed and to move the chefs."""

        # To exit 
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()


        if self.__game_over:
            return  # Skip the rest of the update logic if the game is over
        
        # update service timer
        self.__frame_count += 1
        if self.__frame_count == 30:
            self.__timer += 1 # Total time played
            self.__service_timer -= 1 # Time remaining
            self.__frame_count = 0
            
            # End of service: Go to next level
            if self.__service_timer <= 0:
                print("SERVICE ENDED! Starting next level...")
                self.__level += 1
                self.__orders_to_spawn = 3 + self.__level # Level 2 = 5 orders, Level 3 = 6, etc.
                self.__orders_spawned = 0
                self.__service_timer = 180 # Reset timer
                self.__active_orders = []  # Clear current orders
                self.__order_spawn_timer = 0

            # Update Orders
            for order in self.__active_orders[:]: 
                is_alive = order.update()
                if not is_alive: 
                    self.__active_orders.remove(order)
                    self.__failures += 1
                    self.__score = max(0, self.__score - order.recipe.penalty)
                    print(f"Order for {order.recipe.name} failed!")
                    if self.__failures >= 3:
                        self.__game_over = True

        # spawn orders
        self.__order_spawn_timer += 1
        if self.__order_spawn_timer >= 90: # every 3 seconds
            if len(self.__active_orders) < 3 and self.__timer > 3 and self.__orders_spawned < self.__orders_to_spawn:
                self.__order_spawn_timer = 0
                random_recipe = random.choice(self.recipes)
                self.__active_orders.append(Order(random_recipe))
                self.__orders_spawned += 1
                print(f"New order ({self.__orders_spawned}/{self.__orders_to_spawn}): {random_recipe.name}")

        # Check each direction independently so chefs can move diagonally.
        for chef in (self.__chef1, self.__chef2):
            chef_controls = self.__controls[chef.location]
            horizontal_direction = None
            vertical_direction = None
            # Check if the movement keys are pressed for each chef
            for direction, key_name in chef_controls["movement"].items():
                if pyxel.btn(self.__pyxel_keys[key_name]):
                    chef.move(direction) # Move the chef in the direction if the key is pressed
                    # If both horizontal and vertical directions are pressed, we will combine them to make a diagonal movement.
                    if direction == "left" or direction == "right":
                        horizontal_direction = direction
                    elif direction == "up" or direction == "down":
                        vertical_direction = direction

            # Override previous direction if both horizontal and vertical directions are pressed, to make a diagonal movement.
            if horizontal_direction is not None and vertical_direction is not None:
                chef.direction = horizontal_direction + "-" + vertical_direction

            # btnp detects just one press. Action key is pressed, we will call the act method of the chef.
            if pyxel.btnp(self.__pyxel_keys[chef_controls["action"]]):
                chef.act() # activate the action of the chef (change the acting attribute to True or False, depending on its previous state)


    def draw(self):
        """Pyxel method that also gets executed in every iteration of
        the game (30fps). This is dedicated to draw everything needed on screen.
        """
        # Erasing previous frame
        pyxel.cls(0) 

        # Iterate through the 11 map rows.
        # row represents the vertical position in the map.
        for row in range(len(self.kitchen_map)):
            # Iterate through the 12 characters in this row.
            # column represents the horizontal position.
            for column in range(len(self.kitchen_map[row])):
                pos = self.kitchen_map[row][column]  # Character at this map position
                x = column * self.tiles_size  # Convert column to screen x-coordinate.
                y = row * self.tiles_size # Convert row to screen y-coordinate.
                pyxel.blt(x, y, *self.scenery_images[pos], colkey=self.bg_color_sprites)  # Draw the matching tile.


        # --- UI: Draw Game Over ---
        if self.__game_over:  # If the game is over or Q is pressed, draw the game over screen
            # Draw a dark box in the middle of the screen
            pyxel.rect(30, 70, 132, 40, 0)       # Black background
            pyxel.rectb(30, 70, 132, 40, 7)      # White border
            
            # Draw the text
            pyxel.text(80, 80, "GAME OVER", 8)   # Color 8 is Red
            pyxel.text(67, 95, "Press Q to quit", 7)

        # --- UI: Draw Active Orders ---
        # We divide the left side of the board into 3 slots (x=5, 50, 95)
        order_x = 5
        for i in range(3):
            # Draw a "ticket" background for each order slot
            pyxel.rect(order_x, 2, 40, 28, 1)       # Dark blue background
            pyxel.rectb(order_x, 2, 40, 28, 7)      # White border
            
            # If there is an order in this slot, draw it
            if i < len(self.__active_orders):
                order = self.__active_orders[i]
                
                # Get a short name (first word only: "Gazpacho", "Spanish", "Broken")
                short_name = order.recipe.name.split(" ")[0]
                
                # Draw the short name and the time left
                pyxel.text(order_x + 4, 6, short_name, 7)
                # Draw just the number for the time (no "Time:" text)
                pyxel.text(order_x + 4, 16, "T: " + str(order.time_left), 10) # Color 10 is usually yellow
                
            order_x += 45 # Move to the next slot

        # --- UI: Draw Stats ---
        # Right side stats (x = 145 to 190)
        pyxel.text(145, 6, "TIME: " + str(self.__service_timer), 7) 
        pyxel.text(145, 13, "SCORE: " + str(self.__score), 7)
        pyxel.text(145, 20, "FAILS: " + str(self.__failures), 7)

        # Drawing what is on the stations (must be before drawing the chefs, so they can be drawn on top of the stations)
        for station in self.__stations:
            if station.content is not None:
                if isinstance(station.content, Dish):
                    # Draw the dish on the station
                    pyxel.blt(station.col, station.row, *self.__scenery_images["dish"], colkey=self.bg_color_sprites)
                    # Draw the last ingredient on top of the dish
                    if not station.content.is_empty():
                        last_ingredient = station.content.ingredients[-1]
                        pyxel.blt(station.col, station.row, *last_ingredient.image, colkey=self.bg_color_sprites)
                elif isinstance(station.content, Ingredient):
                    # Draw a raw ingredient sitting on a station
                    pyxel.blt(station.col, station.row, *station.content.image, colkey=self.bg_color_sprites)

        # * used to unpack the sprite tuple
        # Drawing the first chef
        pyxel.blt(self.__chef1.x, self.__chef1.y, *self.__chef1.image, colkey=self.bg_color_sprites)

        # Drawing the second chef
        pyxel.blt(self.__chef2.x, self.__chef2.y, *self.__chef2.image, colkey=self.bg_color_sprites)

        # --- Drawing what the chefs are holding ---
        for chef in (self.__chef1, self.__chef2):
            if chef.carried_item is not None:
                if isinstance(chef.carried_item, Dish):
                    # Calculate position to the right-down of the chef
                    dish_x = chef.x + 12
                    dish_y = chef.y + 4
                    # Draw the empty dish using the sprite from resources.json
                    pyxel.blt(dish_x, dish_y, *self.__scenery_images["dish"], colkey=self.bg_color_sprites)
                    # Draw the last ingredient on top of the dish
                    if not chef.carried_item.is_empty():
                        last_ingredient = chef.carried_item.ingredients[-1]
                        pyxel.blt(dish_x, dish_y, *last_ingredient.image, colkey=self.bg_color_sprites)
                        
                elif isinstance(chef.carried_item, Ingredient):
                    pyxel.blt(chef.x + 12, chef.y + 2, *chef.carried_item.image, colkey=self.bg_color_sprites)

                    
        # Drawing ingredients 
        # y = 20
        # x = 30
        # for ingredient in self.ingredients:
        #     pyxel.blt(x, y, *ingredient.image)
        #     x += 20


    def get_station(self, col: int, row: int):
        """ This method returns the station object that is in the given col and row."""
        for station in self.__stations:
            if station.col == col and station.row == row: # If the station is in the given col and row, return it.
                return station
        return None # return none if there is no station in the given col and row
            
    def serve_dish(self, dish):
        """Called when a chef interacts with the Serve station."""
        if dish.recipe is None:
            print("You can't serve an unfinished dish!")
            self.__failures += 1 # Optional: penalize serving garbage
            if self.__failures >= 3: self.__game_over = True
            return

        # Look for a matching order
        order_found = False
        for order in self.__active_orders:
            if order.recipe.name == dish.recipe:
                self.__active_orders.remove(order)
                self.__score += order.recipe.points
                print(f"Order completed! +{order.recipe.points} points.")
                order_found = True
                return
                
        if not order_found:
            print("No one ordered this!")
            self.__failures += 1
            if self.__failures >= 3: self.__game_over = True

    def bin_dish(self, dish):
        """Called when a chef interacts with the Bin."""
        dish.ingredients.clear() # Empty the dish
        dish.recipe = None
        print("Dish emptied in the bin.")

      