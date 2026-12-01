#!/usr/bin/env python3

# © 2026 norixa0, albertochamaquito8-create. All rights reserved.

class Station:
    def __init__(self, col: int, row: int, kind: str, content: object = None):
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

    # # ---- METHODS ----
    # def draw(self):
    #     """Draw the station's content at its tile position."""
    #     if self.content is not None:
    #         # Convert tile coordinates to pixels before calling Pyxel.
    #         x = self.col * self.TILE_SIZE
    #         y = self.row * self.TILE_SIZE
    #         pyxel.blt(x, y, *self.content.image)

