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
