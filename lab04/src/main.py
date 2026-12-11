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

print("\nChain of responsibility")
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

print("\nIterator")
schedule = CinemaSchedule()
schedule.add_session(MovieSession("12:00", "Начало", 1))
schedule.add_session(MovieSession("15:30", "Интерстеллар", 3))
schedule.add_session(MovieSession("19:10", "Дюна", 2))

print("Расписание на сегодня:")
for session in schedule:
    print(session)
