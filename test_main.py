from copy import deepcopy

import pytest

from main import calculate_delivery


@pytest.fixture
def cart():
    return [
        {"name": "Книга", "price": 500, "weight": 1},
        {"name": "Чайник", "price": 1500, "weight": 2},
    ]


@pytest.mark.parametrize(
    "price, weight, zone, expected",
    [
        (100, 9.9, "region", 600),
        (100, 10, "region", 800),
        (100, 10.1, "region", 800),
        (4999, 1, "city", 300),
        (5000, 1, "city", 0),
        (5001, 1, "city", 0),
    ],
)
def test_boundaries(price, weight, zone, expected):
    items = [{"price": price, "weight": weight}]
    assert calculate_delivery(items, zone, "regular") == expected


def test_city_regular_base_cost(cart):
    assert calculate_delivery(cart, "city", "regular") == 300


def test_region_regular_base_cost(cart):
    assert calculate_delivery(cart, "region", "regular") == 600


def test_free_delivery_only_in_city():
    items = [{"price": 6000, "weight": 1}]
    assert calculate_delivery(items, "city", "regular") == 0
    assert calculate_delivery(items, "region", "regular") == 600


def test_heavy_order_surcharge(cart):
    items = cart + [{"name": "Гантели", "price": 500, "weight": 8}]
    assert calculate_delivery(items, "city", "regular") == 500


def test_vip_discount():
    items = [{"price": 3000, "weight": 1}]
    assert calculate_delivery(items, "region", "vip") == 300


def test_vip_discount_after_heavy_surcharge():
    items = [{"price": 3500, "weight": 12}]
    assert calculate_delivery(items, "region", "vip") == 400


def test_vip_without_enough_sum(cart):
    assert calculate_delivery(cart, "region", "vip") == 600


def test_vip_in_city_with_big_sum_is_free():
    items = [{"price": 7000, "weight": 15}]
    assert calculate_delivery(items, "city", "vip") == 0


def test_empty_cart():
    assert calculate_delivery([], "city", "regular") == 300


def test_zero_price_and_weight():
    items = [{"price": 0, "weight": 0}]
    assert calculate_delivery(items, "region", "regular") == 600


def test_items_not_list():
    with pytest.raises(TypeError, match="items должен быть списком"):
        calculate_delivery({"price": 100, "weight": 1}, "city", "regular")


def test_item_not_dict():
    with pytest.raises(TypeError, match="должен быть словарём"):
        calculate_delivery([100, 200], "city", "regular")


def test_missing_key():
    with pytest.raises(KeyError, match="price и weight"):
        calculate_delivery([{"price": 100}], "city", "regular")


def test_negative_price():
    with pytest.raises(ValueError, match="не могут быть отрицательными"):
        calculate_delivery([{"price": -1, "weight": 1}], "city", "regular")


def test_unknown_zone(cart):
    with pytest.raises(ValueError, match="Неизвестная зона доставки"):
        calculate_delivery(cart, "moon", "regular")


def test_unknown_status(cart):
    with pytest.raises(ValueError, match="Неизвестный статус клиента"):
        calculate_delivery(cart, "city", "gold")


def test_input_not_mutated(cart):
    before = deepcopy(cart)
    calculate_delivery(cart, "region", "vip")
    assert cart == before
