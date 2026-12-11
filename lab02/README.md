
# Лабораторная работа №2
<!-- -->

## Реализация иерархии классов на Python

**Дисциплина:** Технологии программирования

**Студент:** Тодд Роман Ричардович
**Группа:** БИВТ-25-4-6
**Университет:** НИТУ МИСИС, Москва
**Год:** 2026

## Структура работы

```text
lab02/
├── README.md
├── pic1.png
├── pic2.png
└── src/
    ├── main.py
    ├── contracts/
    │   ├── Attacker.py
    │   └── Moveable.py
    └── models/
        ├── Archer.py
        ├── Building.py
        ├── Fort.py
        ├── GameObject.py
        ├── MobileHome.py
        └── Unit.py
```

## Задание

Реализовать иерархию классов

![Картинка 1](./pic1.png)

## Ход работы

### 1. Создание базового класса GameObject

Был создан базовый класс `GameObject`, от которого наследуются все игровые объекты.

Класс содержит следующие приватные атрибуты:

- `__id` — идентификатор объекта, тип `int`;
- `__name` — название объекта, тип `str`;
- `__x` — координата по оси X, тип `int`;
- `__y` — координата по оси Y, тип `int`.

Приватные поля нельзя получать напрямую извне класса. Для чтения значений реализованы методы `getId()`, `getName()`, `getX()` и `getY()`. Изменение координат выполняется защищённым методом `_set_position()`, который используют перемещаемые наследники.

```python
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
```

### 2. Создание интерфейсов Attacker и Moveable

Для определения возможностей игровых объектов были созданы два абстрактных класса.

`Attacker` определяет метод `attack(unit)`, который принимает объект класса `Unit` и позволяет атаковать другой игровой юнит.

```python
class Attacker(ABC):
    @abstractmethod
    def attack(self, unit):
        pass
```

`Moveable` определяет метод `move(x, y)`, который принимает две координаты типа `int` и позволяет изменять положение объекта.

```python
class Moveable(ABC):
    @abstractmethod
    def move(self, x: int, y: int):
        pass
```

### 3. Создание класса Unit

Класс `Unit` наследуется от `GameObject` и описывает игровые подразделения.

Дополнительно он содержит приватный атрибут `__hp` типа `float`, отвечающий за количество здоровья.

В классе реализованы следующие методы:

- `isAlive()` — проверяет, жив ли юнит, возвращает `bool`;
- `getHp()` — возвращает количество здоровья типа `float`;
- `receiveDamage(damage)` — принимает урон типа `float` и уменьшает здоровье юнита.

```python
class Unit(GameObject):
    def __init__(self, id: int, name: str, x: int, y: int, hp: float):
        super().__init__(id, name, x, y)
        self.__hp = hp

    def isAlive(self):
        return self.__hp > 0

    def getHp(self):
        return self.__hp

    def receiveDamage(self, damage: float):
        self.__hp = max(0, self.__hp - damage)
```

### 4. Создание класса Archer

Класс `Archer` наследуется от `Unit` и реализует интерфейсы `Attacker` и `Moveable`.

Реализованы методы:

- `attack(unit)` — принимает объект класса `Unit` и наносит ему 10 единиц урона;
- `move(x, y)` — принимает координаты типа `int` и изменяет положение лучника.

```python
class Archer(Unit, Attacker, Moveable):
    def attack(self, unit):
        unit.receiveDamage(10)

    def move(self, x: int, y: int):
        self._set_position(x, y)
```

### 5. Создание класса Building

Класс `Building` наследуется от `GameObject` и описывает игровые постройки.

Дополнительно содержит приватный атрибут `__built` типа `bool`, который определяет, завершено ли строительство.

Метод `isBuilt()` возвращает значение типа `bool`.

```python
class Building(GameObject):
    def __init__(self, id: int, name: str, x: int, y: int, built: bool):
        super().__init__(id, name, x, y)
        self.__built = built

    def isBuilt(self):
        return self.__built
```

### 6. Создание классов Fort и MobileHome

Класс `Fort` наследуется от `Building` и реализует интерфейс `Attacker`. Метод `attack(unit)` принимает объект класса `Unit` и наносит ему 25 единиц урона.

Класс `MobileHome` наследуется от `Building` и реализует интерфейс `Moveable`. Метод `move(x, y)` принимает координаты типа `int` и изменяет положение постройки.

```python
class Fort(Building, Attacker):
    def attack(self, unit):
        unit.receiveDamage(25)
```

### 7. Типы входных и выходных данных

В программе используются следующие типы данных:

| Переменная или параметр | Тип данных | Назначение |
|---|---|---|
| `id` | `int` | Идентификатор объекта |
| `name` | `str` | Название объекта |
| `x` | `int` | Координата по оси X |
| `y` | `int` | Координата по оси Y |
| `hp` | `float` | Здоровье юнита |
| `damage` | `float` | Получаемый урон |
| `built` | `bool` | Состояние постройки |
| `unit` | `Unit` | Объект юнита, передаваемый для атаки |

Основные выходные данные методов:

- `getId()` — `int`;
- `getName()` — `str`;
- `getX()` и `getY()` — `int`;
- `isAlive()` — `bool`;
- `getHp()` — `float`;
- `isBuilt()` — `bool`;
- `attack()` и `move()` — `None`.

Таким образом, программа использует целочисленные значения, строки, числа с плавающей точкой, логические значения и объекты созданных классов.

### 8. Проверка работы программы

Для проверки были созданы объекты классов `Archer`, `Fort` и `MobileHome`.

Была проверена работа методов атаки, получения урона и перемещения объектов.

```python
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
```

![картинка2](./pic2.png)

## Инкапсуляция

Все данные игровых объектов скрыты в приватных полях: `__id`, `__name`, `__x`, `__y`, `__hp` и `__built`. Внешний код получает значения только через методы `getId()`, `getName()`, `getX()`, `getY()`, `getHp()` и `isBuilt()`.

Методы перемещения не обращаются к координатам напрямую: `Archer` и `MobileHome` вызывают защищённый метод `_set_position()` базового класса. Поэтому изменение координат также остаётся внутри иерархии классов.

Полный исходный код разделён по файлам в каталоге `src/models`, интерфейсы находятся в `src/contracts`, а демонстрация использования классов — в `src/main.py`.

## Результат работы

В ходе лабораторной работы:

1. Создан базовый класс `GameObject`.
2. Реализованы классы `Unit` и `Building`.
3. Созданы абстрактные классы `Attacker` и `Moveable`.
4. Реализованы классы `Archer`, `Fort` и `MobileHome`.
5. Использовано обычное и множественное наследование.
6. Реализованы методы атаки, получения урона и перемещения.
7. Рассмотрены типы входных и выходных данных методов.
8. Инкапсулированы поля классов; доступ к значениям выполняется через методы чтения.
9. Проверена работа созданных классов и их методов.

**В результате лабораторной работы освоены основные принципы объектно-ориентированного программирования на языке Python и реализована иерархия игровых объектов.**
