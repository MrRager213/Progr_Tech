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
