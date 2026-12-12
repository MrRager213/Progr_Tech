# Лабораторная работа №3

## Порождающие паттерны проектирования на Python

**Дисциплина:** Технологии программирования

**Студент:** Тодд Роман Ричардович
**Группа:** БИВТ-25-4-6
**Университет:** НИТУ МИСИС, Москва
**Год:** 2026

## Цель работы

Изучить порождающие паттерны проектирования и реализовать их на языке Python.

## Структура работы

```text
lab03/
├── README.md
└── src/
    ├── main.py
    ├── singleton.py
    ├── factory_method.py
    ├── abstract_factory.py
    └── builder.py
```

## Реализованные паттерны

### Singleton (Одиночка)

В файле `singleton.py` находится класс `ApplicationSettings`. Он хранит настройки приложения: язык и состояние звука. При создании объекта несколько раз возвращается один и тот же экземпляр класса.

В `main.py` меняются настройки через две переменные. Проверка `first_settings is second_settings` показывает, что обе переменные ссылаются на один объект.

**Пример использования (`src/main.py`):**

```python
first_settings = ApplicationSettings()
second_settings = ApplicationSettings()
first_settings.set_language("en")
second_settings.set_sound(False)

print("Это один объект:", first_settings is second_settings)
print(first_settings.get_settings())
```

**Пример работы:**

![Результат работы паттерна Singleton](singleton.png)

### Factory method (Фабричный метод)

В файле `factory_method.py` реализована отправка уведомлений. Абстрактный класс `MessageService` содержит фабричный метод `create_message()`. Конкретные классы `EmailService` и `SmsService` создают разные виды сообщений: `EmailMessage` и `SmsMessage`.

Метод `notify()` не знает, какой именно объект сообщения будет создан. Он работает с объектом, который вернул фабричный метод.

**Пример использования (`src/main.py`):**

```python
email_service = EmailService()
sms_service = SmsService()

print(email_service.notify("Занятие перенесено на пятницу"))
print(sms_service.notify("Занятие перенесено на пятницу"))
```

**Пример работы:**

![Результат работы паттерна Factory method](factory_method.png)

### Abstract factory (Абстрактная фабрика)

В файле `abstract_factory.py` создаются совместимые наборы мебели. Фабрики `OfficeFurnitureFactory` и `CafeFurnitureFactory` создают по два связанных предмета: стул и стол.

Класс `Room` получает фабрику в конструкторе и не зависит от конкретного вида мебели. Поэтому для добавления нового набора мебели достаточно создать новую фабрику и новые классы предметов.

**Пример использования (`src/main.py`):**

```python
office = Room(OfficeFurnitureFactory())
cafe = Room(CafeFurnitureFactory())

print("Для офиса выбрано:", office.get_furniture())
print("Для кафе выбрано:", cafe.get_furniture())
```

**Пример работы:**

![Результат работы паттерна Abstract factory](abstract_factory.png)

### Builder (Строитель)

В файле `builder.py` поэтапно создаётся объект `House`. Он хранит характеристики дома: фундамент, стены, крышу, количество окон и дверей.

Класс `HouseBuilder` последовательно задаёт эти характеристики с помощью методов `build_foundation()`, `build_walls()`, `build_roof()`, `install_windows()` и `install_doors()`. Каждый метод возвращает строитель, поэтому шаги можно объединять в цепочку вызовов. Метод `build()` возвращает готовый объект и подготавливает строитель к следующей сборке.

Класс `HouseDirector` определяет готовые последовательности шагов: `build_small_house()` и `build_large_house()`. В `main.py` создаются и выводятся малый и большой дома.

**Пример использования (`src/main.py`):**

```python
builder = HouseBuilder()
director = HouseDirector(builder)

small_house = director.build_small_house()
large_house = director.build_large_house()

print("Маленький дом:")
print(small_house)
print("\nБольшой дом:")
print(large_house)
```

**Пример работы:**

![Результат работы паттерна Builder](builder.png)

## Полный листинг программы

```python
from abstract_factory import CafeFurnitureFactory, OfficeFurnitureFactory, Room
from builder import HouseBuilder, HouseDirector
from factory_method import EmailService, SmsService
from singleton import ApplicationSettings


print("Singleton")
first_settings = ApplicationSettings()
second_settings = ApplicationSettings()
first_settings.set_language("en")
second_settings.set_sound(False)
print("Это один объект:", first_settings is second_settings)
print(first_settings.get_settings())

print("\nFactory method")
email_service = EmailService()
sms_service = SmsService()
print(email_service.notify("Занятие перенесено на пятницу"))
print(sms_service.notify("Занятие перенесено на пятницу"))

print("\nAbstract factory")
office = Room(OfficeFurnitureFactory())
cafe = Room(CafeFurnitureFactory())
print("Для офиса выбрано:", office.get_furniture())
print("Для кафе выбрано:", cafe.get_furniture())

print("\nBuilder")
builder = HouseBuilder()
director = HouseDirector(builder)
small_house = director.build_small_house()
large_house = director.build_large_house()
print("Маленький дом:")
print(small_house)
print("\nБольшой дом:")
print(large_house)
```

## Запуск программы

Из папки `lab03` нужно выполнить команду:

```powershell
python .\src\main.py
```

## Результат работы

В работе реализованы паттерны Singleton, Factory method, Abstract factory и Builder. Для каждого паттерна создан отдельный пример и показано его использование в файле `main.py`.
