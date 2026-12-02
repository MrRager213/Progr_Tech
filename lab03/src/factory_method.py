from abc import ABC, abstractmethod


class Message(ABC):
    @abstractmethod
    def send(self, text):
        pass


class EmailMessage(Message):
    def send(self, text):
        return "Письмо отправлено на email: " + text


class SmsMessage(Message):
    def send(self, text):
        return "SMS отправлено на телефон: " + text


class MessageService(ABC):
    @abstractmethod
    def create_message(self):
        pass

    def notify(self, text):
        message = self.create_message()
        return message.send(text)


class EmailService(MessageService):
    def create_message(self):
        return EmailMessage()


class SmsService(MessageService):
    def create_message(self):
        return SmsMessage()
