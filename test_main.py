# Шпора
# pytest находит и запускает тесты
# fixture готовит данные для теста
# parametrize запускает один тест с разными наборами данных
# expected это ожидаемый результат
# assert проверяет что условие верно
# raises проверяет что возникла ожидаемая ошибка
# match проверяет текст ошибки по шаблону
# deepcopy создаёт независимую копию данных

from copy import deepcopy
import pytest

from main import delivery_cost  # Берём функцию для проверки


@pytest.fixture
def parcels():
    return {"книги": 2, "одежда": 3}  # Две посылки общим весом 5 кг


@pytest.mark.parametrize("weight, expected", [
    (4, 200), (5, 300), (6, 300),    # Проверяем границу 5 кг
    (9, 300), (10, 450), (11, 450),  # Проверяем границу 10 кг
])
def test_weight(weight, expected):
    assert delivery_cost({"груз": weight}, "город") == expected


# Сравниваем цены в городе и пригороде в разные дни
@pytest.mark.parametrize("zone, weekend, expected", [
    ("город", False, 300),
    ("город", True, 300),
    ("пригород", False, 380),
    ("пригород", True, 430),
], ids=["city-day", "city-weekend", "suburb-day", "suburb-weekend"])
def test_zone(parcels, zone, weekend, expected):
    assert delivery_cost(parcels, zone, weekend) == expected


def test_empty_order():
    # Даже в пригороде в выходной пустой заказ бесплатный
    assert delivery_cost({}, "пригород", True) == 0


def test_minimum_weight():
    # За один килограмм берём только базовую цену
    assert delivery_cost({"письмо": 1}, "город") == 200


# Для каждого случая задаём тип ошибки и её текст
@pytest.mark.parametrize("parcels, zone, weekend, error, message", [
    ([], "город", False, TypeError, "Нужен словарь посылок"),
    ({}, "лес", False, ValueError, "Неизвестная зона"),
    ({}, "город", 1, TypeError, "Выходной задаётся как True или False"),
    ({"груз": 1.5}, "город", False, TypeError, "Вес должен быть целым числом"),
    ({"груз": True}, "город", False, TypeError, "Вес должен быть целым числом"),
    ({"груз": 0}, "город", False, ValueError, "Вес должен быть от 1 кг"),
    ({"груз": -1}, "город", False, ValueError, "Вес должен быть от 1 кг"),
])
def test_invalid_data(parcels, zone, weekend, error, message):
    with pytest.raises(error, match=message):
        delivery_cost(parcels, zone, weekend)  # Передаём неверные данные


def test_no_mutation(parcels):
    original = deepcopy(parcels)  # Запоминаем словарь до расчёта
    delivery_cost(parcels, "пригород", True)
    assert parcels == original  # Проверяем что словарь остался прежним
