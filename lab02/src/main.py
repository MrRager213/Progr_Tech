from models.Fort import Fort
from models.Archer import Archer
from models.MobileHome import MobileHome


archer1 = Archer(1, "Лучник", 5, 10, 100)
archer2 = Archer(2, "Лучник", 5, 10, 100)
fort = Fort(3, "Форт", 3, 4, True)
house = MobileHome(4, "Мобильное строение", 7, 8, True)

print(
    "Первый лучник:",
    archer1.getId(),
    archer1.getName(),
    f"координаты ({archer1.getX()}, {archer1.getY()}),",
    f"здоровье {archer1.getHp()}",
)

archer2.attack(archer1)
fort.attack(archer1)
print("Здоровье после атак:", archer1.getHp())
print("Лучник жив:", archer1.isAlive())

house.move(10, 15)
print("Постройка:", house.getName())
print("Строительство завершено:", house.isBuilt())
print("Координаты дома:", house.getX(), house.getY())
