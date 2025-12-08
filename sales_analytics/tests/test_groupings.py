import pytest
from src.groupings import group_by, revenue_by_group

# ---------------------------------------------------------------------------
# Tests for group_by()
# ---------------------------------------------------------------------------

def test_group_by_basic():
    data = [
        {"region": "West", "value": 1},
        {"region": "East", "value": 2},
        {"region": "West", "value": 3},
    ]

    result = group_by(data, "region")

    assert set(result.keys()) == {"West", "East"}
    assert len(result["West"]) == 2
    assert len(result["East"]) == 1


def test_group_by_single_item():
    data = [{"product": "Laptop", "revenue": 100}]
    result = group_by(data, "product")

    assert set(result.keys()) == {"Laptop"}
    assert result["Laptop"] == data


def test_group_by_empty_list():
    data = []
    result = group_by(data, "region")

    assert result == {}  # No groups


def test_group_by_missing_key():
    data = [{"region": "West"}, {"no_region": "North"}]

    # Should raise KeyError due to missing grouping key
    with pytest.raises(KeyError):
        group_by(data, "region")


def test_group_by_case_sensitivity():
    data = [
        {"salesperson": "alice", "value": 1},
        {"salesperson": "Alice", "value": 2},
    ]

    result = group_by(data, "salesperson")

    # Keys differ because grouping is case-sensitive
    assert set(result.keys()) == {"alice", "Alice"}


def test_group_by_large_dataset():
    data = [{"category": f"Group{i%5}", "val": i} for i in range(1000)]
    result = group_by(data, "category")

    # Expect 5 groups
    assert len(result) == 5
    for key, vals in result.items():
        assert all(v["category"] == key for v in vals)


def test_group_by_sorted_output():
    """
    group_by() should sort internally, so out-of-order input still groups correctly.
    """
    data = [
        {"type": "B", "value": 1},
        {"type": "A", "value": 2},
        {"type": "B", "value": 3},
        {"type": "A", "value": 4},
    ]

    result = group_by(data, "type")

    assert set(result.keys()) == {"A", "B"}
    assert len(result["A"]) == 2
    assert len(result["B"]) == 2


# ---------------------------------------------------------------------------
# Tests for revenue_by_group()
# ---------------------------------------------------------------------------

def test_revenue_by_group_basic():
    data = [
        {"region": "West", "revenue": 100},
        {"region": "West", "revenue": 150},
        {"region": "East", "revenue": 200},
    ]

    result = revenue_by_group(data, "region")

    assert result == {
        "West": 250,
        "East": 200,
    }


def test_revenue_by_group_single_group():
    data = [
        {"product": "Laptop", "revenue": 500},
        {"product": "Laptop", "revenue": 300},
    ]

    result = revenue_by_group(data, "product")

    assert result == {"Laptop": 800}


def test_revenue_by_group_empty():
    data = []
    result = revenue_by_group(data, "region")

    assert result == {}  # No groups → empty dict


def test_revenue_by_group_missing_group_key():
    data = [{"region": "West", "revenue": 100}, {"no_region": "South", "revenue": 50}]

    with pytest.raises(KeyError):
        revenue_by_group(data, "region")


def test_revenue_by_group_missing_revenue_key():
    data = [
        {"region": "West", "revenue": 100},
        {"region": "West"}  # Missing revenue
    ]

    with pytest.raises(KeyError):
        revenue_by_group(data, "region")


def test_revenue_by_group_float_values():
    data = [
        {"region": "South", "revenue": 10.5},
        {"region": "South", "revenue": 20.25},
    ]

    result = revenue_by_group(data, "region")

    assert result["South"] == pytest.approx(30.75)


def test_revenue_by_group_large_dataset():
    data = [{"group": f"G{i % 10}", "revenue": i * 1.5} for i in range(1000)]

    result = revenue_by_group(data, "group")

    # Check 10 groups exist
    assert len(result) == 10

    # Check correctness of summed revenue for one group
    group0_total = sum(row["revenue"] for row in data if row["group"] == "G0")
    assert result["G0"] == pytest.approx(group0_total)


def test_revenue_by_group_case_sensitivity():
    data = [
        {"region": "north", "revenue": 50},
        {"region": "North", "revenue": 75},
    ]

    result = revenue_by_group(data, "region")

    assert result["north"] == 50
    assert result["North"] == 75
    assert len(result) == 2
