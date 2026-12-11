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
