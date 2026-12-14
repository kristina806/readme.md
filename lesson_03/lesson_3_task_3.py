from address import Address
from mailing import Mailing

address_from = Address("123456", "Москва", "ул. Ленина", "10", "5")
address_to = Address("654321", "Санкт-Петербург", "ул. Пушкина", "25", "12")

my_mailing = Mailing(address_to, address_from, 350.50, "TRK987654321")

# Разбиваем длинные адреса на отдельные переменные
from_addr = (
    f"{my_mailing.from_address.index}, "
    f"{my_mailing.from_address.city}, "
    f"{my_mailing.from_address.street}, "
    f"{my_mailing.from_address.house} - "
    f"{my_mailing.from_address.apartment}"
)

to_addr = (
    f"{my_mailing.to_address.index}, "
    f"{my_mailing.to_address.city}, "
    f"{my_mailing.to_address.street}, "
    f"{my_mailing.to_address.house} -"
    f"{my_mailing.to_address.apartment}"
)

# Теперь сам print получается коротким и красивым
print(
    f"Отправление {my_mailing.track} из {from_addr} "
    f"в {to_addr}. Стоимость {my_mailing.cost} рублей."
)
