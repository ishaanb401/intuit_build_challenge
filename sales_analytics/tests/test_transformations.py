import pytest
from src.transformations import compute_revenue, apply_revenue


# ---------------------------------------------------------------------------
# Tests for compute_revenue()
# ---------------------------------------------------------------------------

def test_compute_revenue_basic():
    row = {"units": 3, "unit_price": 10.0}
    result = compute_revenue(row)

    assert result["revenue"] == 30.0
    # Ensure original keys remain
    assert result["units"] == 3
    assert result["unit_price"] == 10.0


def test_compute_revenue_zero_values():
    row = {"units": 0, "unit_price": 100}
    result = compute_revenue(row)

    assert result["revenue"] == 0


def test_compute_revenue_float_values():
    row = {"units": 3, "unit_price": 2.75}
    result = compute_revenue(row)

    assert result["revenue"] == pytest.approx(8.25)


def test_compute_revenue_negative_values():
    row = {"units": -2, "unit_price": 50}
    result = compute_revenue(row)

    assert result["revenue"] == -100


def test_compute_revenue_missing_units():
    row = {"unit_price": 10}
    with pytest.raises(KeyError):
        compute_revenue(row)


def test_compute_revenue_missing_unit_price():
    row = {"units": 5}
    with pytest.raises(KeyError):
        compute_revenue(row)


def test_compute_revenue_invalid_types():
    row = {"units": "five", "unit_price": 10}
    with pytest.raises(TypeError):
        compute_revenue(row)


def test_compute_revenue_does_not_modify_original():
    row = {"units": 3, "unit_price": 10}
    original_copy = row.copy()

    compute_revenue(row)

    assert row == original_copy  # compute_revenue should not mutate input


def test_compute_revenue_existing_revenue_key_is_overridden():
    row = {"units": 2, "unit_price": 5, "revenue": 999}
    result = compute_revenue(row)

    assert result["revenue"] == 10  # Should compute correctly, not keep old value


# ---------------------------------------------------------------------------
# Tests for apply_revenue()
# ---------------------------------------------------------------------------

def test_apply_revenue_basic():
    data = [
        {"units": 2, "unit_price": 5},
        {"units": 3, "unit_price": 10},
    ]

    result = apply_revenue(data)

    assert result[0]["revenue"] == 10
    assert result[1]["revenue"] == 30


def test_apply_revenue_empty_list():
    data = []
    result = apply_revenue(data)

    assert result == []


def test_apply_revenue_large_dataset():
    data = [{"units": i, "unit_price": 2} for i in range(1000)]
    result = apply_revenue(data)

    for i in range(1000):
        assert result[i]["revenue"] == i * 2


def test_apply_revenue_invalid_row():
    data = [
        {"units": 2, "unit_price": 5},
        {"units": "not_number", "unit_price": 10},  # Error expected here
    ]

    with pytest.raises(TypeError):
        apply_revenue(data)


def test_apply_revenue_output_is_new_objects():
    data = [{"units": 2, "unit_price": 5}]
    result = apply_revenue(data)

    # Modified copies, not the same dict references
    assert data[0] is not result[0]
    assert result[0]["revenue"] == 10


def test_apply_revenue_revenue_not_in_input():
    data = [{"units": 1, "unit_price": 7}]
    result = apply_revenue(data)
    assert "revenue" in result[0]
