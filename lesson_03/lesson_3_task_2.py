from smartphone import Smartphone

catalog = [
    Smartphone("Apple", "iPhone 13", "+79110001100"),
    Smartphone("Samsung", "Galaxy S21", "+7911002200"),
    Smartphone("Xiaomi", "Mi 11", "+7921001100"),
    Smartphone("Google", "Pixel 6", "+7914002200"),
    Smartphone("Huawei", "P50", "+7955001100")
]

for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.phone_number}")
