import pytest
from src.aggregations import total_revenue, total_units, average_order_value

# --- Tests for total_revenue() ----------------------------------------------

def test_total_revenue_basic():
    data = [{"revenue": 100}, {"revenue": 200}]
    assert total_revenue(data) == 300


def test_total_revenue_zero_values():
    data = [{"revenue": 0}, {"revenue": 0}]
    assert total_revenue(data) == 0


def test_total_revenue_negative_values():
    data = [{"revenue": -50}, {"revenue": 100}]
    assert total_revenue(data) == 50


def test_total_revenue_missing_key():
    # Should raise KeyError when revenue key is missing
    data = [{"revenue": 100}, {}]
    with pytest.raises(KeyError):
        total_revenue(data)


def test_total_revenue_large_dataset():
    data = [{"revenue": i} for i in range(1_000)]
    assert total_revenue(data) == sum(range(1_000))


def test_total_revenue_floats():
    data = [{"revenue": 10.5}, {"revenue": 20.2}]
    assert total_revenue(data) == pytest.approx(30.7)


def test_total_revenue_empty():
    data = []
    assert total_revenue(data) == 0   # Because reduce starts with initial value 0


# --- Tests for total_units() -------------------------------------------------

def test_total_units_basic():
    data = [{"units": 5}, {"units": 3}]
    assert total_units(data) == 8


def test_total_units_empty():
    data = []
    assert total_units(data) == 0


def test_total_units_negative():
    # Negative units shouldn't normally occur, but test behavior
    data = [{"units": -5}, {"units": 10}]
    assert total_units(data) == 5


# --- Tests for average_order_value() -----------------------------------------

def test_average_order_value_basic():
    data = [{"revenue": 100}, {"revenue": 200}]
    # avg = 300 / 2
    assert average_order_value(data) == 150


def test_average_order_value_empty():
    data = []
    assert average_order_value(data) == 0


def test_average_order_value_float_precision():
    data = [{"revenue": 5.5}, {"revenue": 4.5}]
    assert average_order_value(data) == pytest.approx(5.0)


def test_average_order_value_mixed_large():
    data = [{"revenue": i * 2} for i in range(100)]
    expected = sum(i * 2 for i in range(100)) / len(data)
    assert average_order_value(data) == expected
