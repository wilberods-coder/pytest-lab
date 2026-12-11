def delivery_cost(parcels, zone, weekend=False):
    """Вернуть стоимость доставки в рублях. Исходный словарь не меняется.

    parcels — словарь {название посылки: вес в целых кг}.
    zone — "город" или "пригород", weekend — True в выходной.
    Пустой заказ стоит 0 руб. Базовая цена доставки — 200 руб.
    За общий вес от 5 до 9 кг доплата 100 руб., от 10 кг — 250 руб.
    Пригород добавляет 80 руб., а в выходной ещё 50 руб.

    TypeError — parcels не словарь, вес не целый или weekend не bool.
    ValueError — неизвестная зона или вес меньше 1 кг.
    """
    if not isinstance(parcels, dict):
        raise TypeError("Нужен словарь посылок")
    if zone not in ("город", "пригород"):
        raise ValueError("Неизвестная зона")
    if type(weekend) is not bool:
        raise TypeError("Выходной задаётся как True или False")

    total_weight = 0
    for weight in parcels.values():
        if type(weight) is not int:
            raise TypeError("Вес должен быть целым числом")
        if weight < 1:
            raise ValueError("Вес должен быть от 1 кг")
        total_weight += weight

    if not parcels:
        return 0

    price = 200
    if total_weight >= 10:
        price += 250
    elif total_weight >= 5:
        price += 100

    if zone == "пригород":
        price += 80
    if zone == "пригород" and weekend:
        price += 50
    return price
