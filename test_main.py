from copy import deepcopy

import pytest

from main import delivery_cost


@pytest.fixture
def parcels():
    return {"книги": 2, "одежда": 3}


@pytest.mark.parametrize("weight, expected", [
    (4, 200), (5, 300), (6, 300),
    (9, 300), (10, 450), (11, 450),
])
def test_weight(weight, expected):
    assert delivery_cost({"груз": weight}, "город") == expected


@pytest.mark.parametrize("zone, weekend, expected", [
    ("город", False, 300),
    ("город", True, 300),
    ("пригород", False, 380),
    ("пригород", True, 430),
], ids=["city-day", "city-weekend", "suburb-day", "suburb-weekend"])
def test_zone(parcels, zone, weekend, expected):
    assert delivery_cost(parcels, zone, weekend) == expected


def test_empty_order():
    assert delivery_cost({}, "пригород", True) == 0


def test_minimum_weight():
    assert delivery_cost({"письмо": 1}, "город") == 200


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
        delivery_cost(parcels, zone, weekend)


def test_no_mutation(parcels):
    original = deepcopy(parcels)
    delivery_cost(parcels, "пригород", True)
    assert parcels == original
