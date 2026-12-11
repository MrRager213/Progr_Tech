# Лабораторная работа №4
<!-- -->

## Поведенческие паттерны проектирования на Python

**Дисциплина:** Технологии программирования

**Студент:** Тодд Роман Ричардович
**Группа:** БИВТ-25-4-6
**Университет:** НИТУ МИСИС, Москва
**Год:** 2026

## Цель работы

Изучить поведенческие паттерны проектирования и реализовать их на языке Python.

## Структурa рaботы
```text
lab04/
├── README.md
├── pic1.png
├── pic2.png
├── pic3.png
└── src/
    ├── main.py
    ├── strategy.py
    ├── chain_of_responsibility.py
    └── iterator.py
```

## Реализованные паттерны

### Strategy (Стратегия)

В файле `strategy.py` рассчитывается стоимость билета в кино. Класс `Ticket` хранит фильм и обычную цену билета. Способ расчёта цены можно поменять через метод `set_price_strategy()`.

Классы `RegularPrice`, `StudentPrice` и `MorningPrice` реализуют разные варианты цены. Благодаря этому класс билета не содержит условий для каждого тарифа и работает с любой стратегией через общий метод `get_price()`.

### Chain of responsibility (Цепочка обязанностей)

В файле `chain_of_responsibility.py` вопросы посетителей кинотеатра передаются сотрудникам по очереди. Кассир отвечает за билеты, администратор — за залы, а сотрудник бюро находок — за потерянные вещи.

Каждый сотрудник проверяет тему вопроса. Если он не может на него ответить, вопрос передаётся следующему сотруднику. В `main.py` также показан вопрос, для которого подходящего сотрудника нет.

### Iterator (Итератор)

В файле `iterator.py` реализовано расписание кинотеатра. Класс `CinemaSchedule` хранит сеансы, а `ScheduleIterator` возвращает их по одному.

За счёт методов `__iter__()` и `__next__()` расписание можно перебрать в обычном цикле `for`, не обращаясь к внутреннему списку сеансов.

## Запуск программы

Из папки `lab04` нужно выполнить команду:

```powershell
python .\src\main.py
```

## Результат работы

В работе реализованы паттерны Strategy, Chain of responsibility и Iterator. Для каждого паттерна создан отдельный пример, а его работа показана в файле `main.py`.

## Скриншоты выполнения

### Strategy

![Результат работы стратегии](./pic1.png)

### Chain of responsibility

![Результат работы цепочки обязанностей](./pic2.png)

### Iterator

![Результат работы итератора](./pic3.png)

## Листинг программы

### `src/strategy.py`

```python
from abc import ABC, abstractmethod


class TicketPriceStrategy(ABC):
    @abstractmethod
    def get_price(self, base_price):
        pass


class RegularPrice(TicketPriceStrategy):
    def get_price(self, base_price):
        return base_price


class StudentPrice(TicketPriceStrategy):
    def get_price(self, base_price):
        return int(base_price * 0.8)


class MorningPrice(TicketPriceStrategy):
    def get_price(self, base_price):
        return int(base_price * 0.7)


class Ticket:
    def __init__(self, movie, base_price):
        self.movie = movie
        self.base_price = base_price
        self.price_strategy = RegularPrice()

    def set_price_strategy(self, price_strategy):
        self.price_strategy = price_strategy

    def get_price(self):
        return self.price_strategy.get_price(self.base_price)
```

### `src/chain_of_responsibility.py`

```python
from abc import ABC, abstractmethod


class CinemaQuestion:
    def __init__(self, topic, text):
        self.topic = topic
        self.text = text


class CinemaEmployee(ABC):
    def __init__(self):
        self.next_employee = None

    def set_next(self, employee):
        self.next_employee = employee
        return employee

    def handle(self, question):
        if self.can_answer(question):
            return self.answer(question)
        if self.next_employee is not None:
            return self.next_employee.handle(question)
        return "На этот вопрос пока нет ответа: " + question.text

    @abstractmethod
    def can_answer(self, question):
        pass

    @abstractmethod
    def answer(self, question):
        pass


class Cashier(CinemaEmployee):
    def can_answer(self, question):
        return question.topic == "ticket"

    def answer(self, question):
        return "Кассир: вопрос по билету принят. " + question.text


class Administrator(CinemaEmployee):
    def can_answer(self, question):
        return question.topic == "hall"

    def answer(self, question):
        return "Администратор: помогу с вопросом по залу. " + question.text


class LostAndFoundEmployee(CinemaEmployee):
    def can_answer(self, question):
        return question.topic == "lost_item"

    def answer(self, question):
        return "Сотрудник бюро находок: записал информацию. " + question.text
```

### `src/iterator.py`

```python
class MovieSession:
    def __init__(self, time, movie, hall):
        self.time = time
        self.movie = movie
        self.hall = hall

    def __str__(self):
        return self.time + " — " + self.movie + ", зал " + str(self.hall)


class ScheduleIterator:
    def __init__(self, sessions):
        self.sessions = sessions
        self.position = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.position >= len(self.sessions):
            raise StopIteration
        session = self.sessions[self.position]
        self.position += 1
        return session


class CinemaSchedule:
    def __init__(self):
        self.sessions = []

    def add_session(self, session):
        self.sessions.append(session)

    def __iter__(self):
        return ScheduleIterator(self.sessions)
```

### `src/main.py`

```python
from chain_of_responsibility import (
    Administrator,
    Cashier,
    CinemaQuestion,
    LostAndFoundEmployee,
)
from iterator import CinemaSchedule, MovieSession
from strategy import MorningPrice, StudentPrice, Ticket


print("Strategy")
ticket = Ticket("Побег из Шоушенка", 500)
print("Обычный билет:", ticket.get_price(), "руб.")
ticket.set_price_strategy(StudentPrice())
print("Студенческий билет:", ticket.get_price(), "руб.")
ticket.set_price_strategy(MorningPrice())
print("Утренний билет:", ticket.get_price(), "руб.")

print("\\nChain of responsibility")
cashier = Cashier()
administrator = Administrator()
lost_and_found = LostAndFoundEmployee()
cashier.set_next(administrator).set_next(lost_and_found)

questions = [
    CinemaQuestion("ticket", "Можно вернуть билет на вечерний сеанс?"),
    CinemaQuestion("hall", "В каком зале идёт фильм?"),
    CinemaQuestion("lost_item", "После сеанса я не нашёл зонт."),
    CinemaQuestion("food", "До скольки работает бар?"),
]

for question in questions:
    print(cashier.handle(question))

print("\\nIterator")
schedule = CinemaSchedule()
schedule.add_session(MovieSession("12:00", "Начало", 1))
schedule.add_session(MovieSession("15:30", "Интерстеллар", 3))
schedule.add_session(MovieSession("19:10", "Дюна", 2))

print("Расписание на сегодня:")
for session in schedule:
    print(session)
```
