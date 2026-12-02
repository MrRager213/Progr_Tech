from models.GameObject import GameObject


class Building(GameObject):
    def __init__(self, id: int, name: str, x: int, y: int, built: bool):
        super().__init__(id, name, x, y)
        self.__built = built

    def isBuilt(self):
        return self.__built
