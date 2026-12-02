from abc import ABC, abstractmethod


class Chair(ABC):
    @abstractmethod
    def get_description(self):
        pass


class Table(ABC):
    @abstractmethod
    def get_description(self):
        pass


class OfficeChair(Chair):
    def get_description(self):
        return "Офисное кресло"


class OfficeTable(Table):
    def get_description(self):
        return "Офисный стол"


class CafeChair(Chair):
    def get_description(self):
        return "Стул для кафе"


class CafeTable(Table):
    def get_description(self):
        return "Стол для кафе"


class FurnitureFactory(ABC):
    @abstractmethod
    def create_chair(self):
        pass

    @abstractmethod
    def create_table(self):
        pass


class OfficeFurnitureFactory(FurnitureFactory):
    def create_chair(self):
        return OfficeChair()

    def create_table(self):
        return OfficeTable()


class CafeFurnitureFactory(FurnitureFactory):
    def create_chair(self):
        return CafeChair()

    def create_table(self):
        return CafeTable()


class Room:
    def __init__(self, factory):
        self.chair = factory.create_chair()
        self.table = factory.create_table()

    def get_furniture(self):
        return self.chair.get_description() + " и " + self.table.get_description()
