#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

from objects.Dish import Dish
from objects.Ingredient import Ingredient

class Chef:
    def __init__(self, x: int, y: int, location: str, board: "Board"):
        """ Creates a chef.
        :param x: starting x position in pixels
        :param y: starting y position in pixels
        :param location: zone of the chef, "upper" or "lower"
        :param board: the Board object the chef belongs to
        """
        # Board object, compulsory.
        self.__board = board

        # Assign attributes
        self.x = x
        self.y = y
        self.location = location
        self.direction = "up" # The sprite will change when the chef moves

        # At the beginning it has nothing in its hands
        self.carried_item = None


    # ---- PROPERTIES ---- 
    @property
    def board(self) -> "Board":
        return self.__board
    
    @property
    def x(self) -> int:
        return self.__x

    @property
    def y(self) -> int:
        return self.__y

    @property
    def location(self) -> str:
        return self.__location

    @property
    def direction(self) -> str:
        return self.__direction
    
    @property
    def image(self) -> tuple:
        """Image is a read only attribute, that will depend initially
        on the POSITION. The image is a tuple with the coordinates of
        the image in the image bank. (image_bank, starting_x,
        starting_y, horizontal_size, vertical_size)
        """
        if self.__location in self.__board.chef_images:
            return tuple(self.__board.chef_images[self.__location][self.__direction])

    @property
    def carried_item(self) -> object:
        return self.__carried_item


    # ---- SETTERS ----
    @x.setter
    def x(self, x: int):
        if not isinstance(x, int):
            raise TypeError("The x position must be an int")
        if x < 0:
            raise ValueError("The x cannot be negative")
        self.__x = x

    @y.setter
    def y(self, y: int):
        if not isinstance(y, int):
            raise TypeError("The y position must be an int")
        if y < 0:
            raise ValueError("The y cannot be negative")
        self.__y = y

    @location.setter
    def location(self, location: str):
        if not isinstance(location, str):
            raise TypeError("The position of the Chef must be a str")
        if location.lower() not in self.__board.chef_positions:
            raise ValueError("The valid positions are " + str(self.__board.chef_positions))
        # We create it as private constant as Chefs will never change area
        self.__location = location.lower()

    @direction.setter
    def direction(self, direction: str):
        if not isinstance(direction, str):
            raise TypeError("The direction must be a string")
        if direction.lower() not in self.__board.chef_directions:
            raise ValueError("The valid directions are " + str(self.__board.chef_directions))
        self.__direction = direction.lower()

    @carried_item.setter
    def carried_item(self, item: object):
        if not isinstance(item, (object, type(None))):
            raise TypeError("The 'carried_item' attribute must be an object or None")
        self.__carried_item = item


    # ---- METHODS ---- 
    def reset(self, x: int, y: int):
        """ Puts the chef back at the start of a new service: at its starting
        position, looking up and with empty hands.
        :param x: starting x position in pixels
        :param y: starting y position in pixels
        """
        self.x = x
        self.y = y
        self.direction = "up"
        self.carried_item = None

    def move(self, direction: str):
        """ Moving the chef inside the floor of its zone
        :param direction: a string containing the direction to move
        :return: None
        """
        board_x_size = self.__board.width
        # Top and bottom y limits of the floor of this chef's zone
        limits = self.__board.chef_limits[self.__location]

        # If direction is not valid, it will raise an error in the setter of direction
        self.direction = direction.lower() # Change the direction of the chef to the new one (for sprite animation)
        # We can move the chef to the right if its x + size is < width
        if direction == "right" and self.x + self.image[3] < board_x_size:
            self.x += 2
        # We can move the chef to the left if its x-coordinate is > 0
        elif direction == "left" and self.x > 0:
            self.x -= 2
        # We can move it up if it is below the top limit of its zone
        elif direction == "up" and self.y > limits["top"]:
            self.y -= 2
        # We can move it down if it is above the bottom limit of its zone
        elif direction == "down" and self.y < limits["bottom"]:
            self.y += 2


    def get_facing_tile(self):
            """ This method returns the tile that the chef is facing, based on its direction and position.
            :return: a tuple with the coordinates of the tile that the chef is facing (x, y)
            """
            tiles_size = self.__board.tiles_size # the size of the tiles in the board 
            proximity_action_distance = self.__board.proximity_action_distance
            # We will check the direction of the chef and its position to return the tile that it is facing. We will also check if the chef is close enough to the tile to interact with it, based on the proximity_action_distance attribute.
            if self.direction == "up" or self.direction == "left-up" or self.direction == "right-up":
                if self.location == "upper" and self.y in range(tiles_size*2, tiles_size*3 + proximity_action_distance): # checks if the chef in within range to interact.
                    return (int((self.x + tiles_size/2)//tiles_size)*tiles_size, tiles_size*2) # returns (x,y) of the tile (station) that the chef is facing. 
                if self.location == "lower" and self.y in range(tiles_size*6, tiles_size*7 + proximity_action_distance): # same but for the lower chef looking at the middle stations.
                    return (int((self.x + tiles_size/2)//tiles_size)*tiles_size, tiles_size*6)
                
            if self.direction == "down" or self.direction == "left-down" or self.direction == "right-down": # we do the same but for the down direction, checking if the chef is close enough to the tile to interact with it.
                if self.location == "upper" and self.y in range(tiles_size*5 - proximity_action_distance, tiles_size*6):
                    return (int((self.x + tiles_size/2)//tiles_size)*tiles_size, tiles_size*6)
                if self.location == "lower" and self.y in range(tiles_size*9 - proximity_action_distance, tiles_size*10):
                    return (int((self.x + tiles_size/2)//tiles_size)*tiles_size, tiles_size*10)
            return None # if the chef is not facing any tile or is not close enough to interact with it, return None

    def get_facing_station(self):
        """ Returns the Station object the chef is facing, or None if there is none.
        :return: Station or None
        """
        tile = self.get_facing_tile() # get the tile that the chef is facing
        if tile is None:
            return None
        return self.__board.get_station(tile[0], tile[1]) # find the station that is in that tile

    def act(self):
        """ This method allows the chef to interact with the station it is facing.
        What happens depends on the station and on what the chef is carrying.
        :return: None
        """
        station = self.get_facing_station()
        if station is None:
            return # Not facing any station, the action key does nothing

        if self.carried_item is None:
            self.act_empty_handed(station)
        else:
            self.act_with_dish(station)

    def act_empty_handed(self, station: "Station"):
        """ Action when the chef has nothing in its hands.
        :param station: the Station the chef is facing
        """
        # Get a new empty dish from the Plates stack
        if station.kind == "Plates":
            self.carried_item = Dish(self.__board)
            print("Picked up a new empty dish from the Plates stack")
        # Pick up the dish that is on the station
        elif isinstance(station.content, Dish):
            self.carried_item = station.content
            station.content = None
            print(f"Picked up dish from {station.kind}")

    def act_with_dish(self, station: "Station"):
        """ Action when the chef is carrying a dish.
        :param station: the Station the chef is facing
        """
        dish = self.carried_item

        # Drawer: add one raw ingredient to the dish
        if station.kind in self.__board.ingredients:
            dish.add_ingredient(Ingredient(station.kind, self.__board))
            print(f"Added {station.kind} to dish, now has {len(dish.ingredients)} ingredients")

        # Surface (pass, counter, board, pan, blender)
        elif station.kind in self.__board.is_surface_station:
            if station.content is None:
                # Free surface: leave the dish there
                station.content = dish
                self.carried_item = None
                print(f"Left dish on {station.kind}")
                station.process(self.__board.recipes, self.__board.choppable_ingredients, self.__board.equipment_result_state)
            elif not dish.is_empty():
                # The station already holds a dish: pour our food into that dish
                dish.pour_into(station.content)
                print(f"Poured the dish into the dish on {station.kind}")
                station.process(self.__board.recipes, self.__board.choppable_ingredients, self.__board.equipment_result_state)

        # Delivery counter: only a full dish can be handed in, and then it disappears
        elif station.kind == "Serve":
            if not dish.is_empty():
                self.__board.serve_dish(dish)
                self.carried_item = None

        # Bin: the food is lost but the chef keeps the empty dish
        elif station.kind == "Bin":
            self.__board.bin_dish(dish)
