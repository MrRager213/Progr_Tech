class GameObject:
    def __init__(self, id: int, name: str, x: int, y: int):
        self.__id = id
        self.__name = name
        self.__x = x
        self.__y = y

    def getId(self):
        return self.__id

    def getName(self):
        return self.__name

    def getX(self):
        return self.__x

    def getY(self):
        return self.__y

    def _set_position(self, x: int, y: int):
        self.__x = x
        self.__y = y
