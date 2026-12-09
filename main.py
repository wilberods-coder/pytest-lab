"""Расчёт стоимости доставки заказа."""

BASE_COST = {"city": 300, "region": 600}
HEAVY_WEIGHT = 10
HEAVY_SURCHARGE = 200
FREE_FROM = 5000
VIP_FROM = 3000


def calculate_delivery(items, zone, client_status):
    """Возвращает стоимость доставки в рублях."""
    if not isinstance(items, list):
        raise TypeError("items должен быть списком")
    if zone not in BASE_COST:
        raise ValueError(f"Неизвестная зона доставки: {zone}")
    if client_status not in ("regular", "vip"):
        raise ValueError(f"Неизвестный статус клиента: {client_status}")

    total_price = 0
    total_weight = 0
    for item in items:
        if not isinstance(item, dict):
            raise TypeError("Каждый товар должен быть словарём")
        if "price" not in item or "weight" not in item:
            raise KeyError("У товара должны быть ключи price и weight")

        price, weight = item["price"], item["weight"]
        if price < 0 or weight < 0:
            raise ValueError("Цена и вес не могут быть отрицательными")
        total_price += price
        total_weight += weight

    if zone == "city" and total_price >= FREE_FROM:
        return 0

    cost = BASE_COST[zone]
    if total_weight >= HEAVY_WEIGHT:
        cost += HEAVY_SURCHARGE
    if client_status == "vip" and total_price >= VIP_FROM:
        return cost // 2
    return cost
