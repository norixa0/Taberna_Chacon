#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

from objects.Dish import Dish
from objects.Ingredient import Ingredient

class Chef:
    def __init__(self, x: int, y: int, location: str, board: "Board"):
        # Board object, compulsory.
        self.__board = board

        # Assign attributes
        self.x = x
        self.y = y
        self.location = location
        self.direction = "up" # Default direction is down, but it will change when the chef moves

        # At the beginning it has no item and is not acting
        # Set attribs with properties and setters
        self.carried_item = None
        self.acting = False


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

    @property
    def acting(self) -> bool:
        return self.__acting
    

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

    @acting.setter
    def acting(self, acting: bool):
        if not isinstance(acting, bool):
            raise TypeError("The 'acting' attribute must be a bool")
        self.__acting = acting


    # ---- METHODS ---- 
    def move(self, direction: str):
        """ Moving the chef
        :param direction: a string containing the direction to move
        :return: None
        """

        board_x_size = self.__board.width
        board_y_size = self.__board.height

        # If direction is not valid, it will raise an error in the setter of direction
        self.direction = direction.lower() # Change the direction of the chef to the new one (for sprite animation)
        # We can move the chef to the right if its x + size is < width
        if direction == "right" and self.x + self.image[3] < board_x_size:
            self.x += 2
        # We can move the chef to the left if its x-coordinate is > 0
        elif direction == "left" and self.x > 0:
            self.x -= 2
        # We can move it up if its y > 0
        elif direction == 'up' and self.y > 0:
            if self.__location == "lower" and self.y - 1 > 14 + (board_y_size // 2): # We add 14 to avoid the chef going into the middle line, and we add half of the board height to avoid going into the upper area
                self.y -= 2
            elif self.__location == "upper" and self.y - 1 > 36: # We add 36 to avoid the chef going into the upper area, as the upper area starts at y=36
                self.y -= 2
        # Finally, it can be moved down if its y + size is < height
        elif direction == "down" and self.y + self.image[4] < board_y_size:
            if self.__location == "lower" and self.y + 1 < board_y_size - 32: # We add 32 to avoid the chef going into the lower area, as the lower area starts at y=board_y_size-32
                self.y += 2
            elif self.__location == "upper" and self.y + 1 < (board_y_size // 2) - 8: # We add 8 to avoid the chef going into the middle line, and we add half of the board height to avoid going into the lower area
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

    def act(self):
        """ This method allows the chef to interact with items.
        :return: None
        """
        self.acting = not self.acting 
        tile = self.get_facing_tile() # get the tile that the chef is facing
        if not tile: 
            return # if the chef is not facing any tile, skip the rest of the method
        
        station = self.__board.get_station(tile[0], tile[1]) # find the station that is in that tile
        if station is None: 
            return # if there is no station in that tile, skip the rest of the method
        
        # --- IF CHEF HAS EMPTY HANDS ---
        if self.carried_item is None:
            # Get a new empty dish from the Plates stack
            if station.kind == "Plates":
                self.carried_item = Dish(self.board)
                
            # Pick up whatever is on the station (a dish with food, or a pan with food)
            elif station.content is not None:
                self.carried_item = station.content
                station.content = None
                print(f"Picked up item from {station.kind}")

        # --- IF CHEF IS CARRYING A DISH ---
        else:
            if isinstance(self.carried_item, Dish):
                # Add ingredient from a drawer
                if station.kind in self.board.ingredients:
                    ingredient = Ingredient(
                        station.kind.lower(),
                        images=self.board.ingredient_images,
                    )
                    self.carried_item.add_ingredient(ingredient)
                    print(f"Added {station.kind} to dish, now has {len(self.carried_item.ingredients)} ingredients")
                    
                # Leave the dish on an empty station
                elif station.content is None and station.kind in self.board.is_surface_station:
                    station.content = self.carried_item
                    self.carried_item = None
                    print(f"Left dish on {station.kind}")