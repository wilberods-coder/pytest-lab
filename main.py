# Шпора
# dict хранит пары из ключа и значения
# Здесь ключ это название посылки а значение это вес
# isinstance проверяет тип объекта
# type возвращает точный тип значения
# int это целое число
# bool это тип со значениями True и False
# raise прерывает работу функции и сообщает об ошибке
# TypeError означает неверный тип
# ValueError означает недопустимое значение

# По умолчанию считаем день будним
def delivery_cost(parcels, zone, weekend=False):
    if not isinstance(parcels, dict):
        raise TypeError("Нужен словарь посылок")
    if zone not in ("город", "пригород"):  # Проверяем зону
        raise ValueError("Неизвестная зона")
    if type(weekend) is not bool:  # Принимаем только True или False
        raise TypeError("Выходной задаётся как True или False")

    total_weight = 0  # Начинаем подсчёт веса с нуля
    for weight in parcels.values():  # Берём вес каждой посылки
        if type(weight) is not int:
            raise TypeError("Вес должен быть целым числом")
        if weight < 1:
            raise ValueError("Вес должен быть от 1 кг")
        total_weight += weight  # Прибавляем вес к общему

    if not parcels:  # За пустой заказ платить не нужно
        return 0

    price = 200  # Базовая цена в рублях
    if total_weight >= 10:
        price += 250  # Доплата от 10 кг
    elif total_weight >= 5:
        price += 100  # Доплата от 5 до 9 кг

    if zone == "пригород":
        price += 80  # Доплата за пригород
    if zone == "пригород" and weekend:  # Нужны оба условия
        price += 50  # Ещё одна доплата за выходной в пригороде
    return price  # Возвращаем итог в рублях
