from models.GameObject import GameObject
from abc import ABC, abstractmethod

class Moveable(GameObject):
    def move(self, x=int, y=int):
        pass