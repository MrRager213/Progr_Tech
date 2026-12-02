class House:
    foundation: str = ""
    walls: str = ""
    roof: str = ""
    windows: int = 0
    doors: int = 0

    def __str__(self):
        return (
            f"Дом:\n"
            f"Фундамент: {self.foundation}\n"
            f"Стены: {self.walls}\n"
            f"Крыша: {self.roof}\n"
            f"Окна: {self.windows}\n"
            f"Двери: {self.doors}"
        )


class HouseBuilder:

    def __init__(self):
        self.house = House()

    def build_foundation(self):
        self.house.foundation = "Бетонный фундамент"
        return self

    def build_walls(self):
        self.house.walls = "Кирпичные стены"
        return self

    def build_roof(self):
        self.house.roof = "Черепичная крыша"
        return self

    def install_windows(self, count):
        self.house.windows = count
        return self

    def install_doors(self, count):
        self.house.doors = count
        return self

    def build(self):
        result = self.house
        self.house = House()
        return result


class HouseDirector:

    def __init__(self, builder):
        self.builder = builder

    def build_small_house(self):
        return (
            self.builder
            .build_foundation()
            .build_walls()
            .build_roof()
            .install_windows(4)
            .install_doors(1)
            .build()
        )

    def build_large_house(self):
        return (
            self.builder
            .build_foundation()
            .build_walls()
            .build_roof()
            .install_windows(10)
            .install_doors(3)
            .build()
        )
