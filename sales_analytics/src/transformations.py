def compute_revenue(row):
    """
    Calculate the revenue for a single transaction row.
    Computes revenue by multiplying the number of units sold by the unit price,
    and adds this calculated value to the original row data.
    Args:
        row (dict): A dictionary containing transaction data with at least
                   'units' and 'unit_price' keys.
    Returns:
        dict: The original row dictionary with an additional 'revenue' key
              containing the calculated revenue value (units * unit_price).
    Example:
        >>> compute_revenue({'units': 5, 'unit_price': 10.0})
        {'units': 5, 'unit_price': 10.0, 'revenue': 50.0}
    """
    """
    Apply revenue calculation to a list of transaction rows.
    Iterates through all rows in the provided data and computes the revenue
    for each transaction using the compute_revenue function.
    Args:
        data (list): A list of dictionaries, where each dictionary represents
                    a transaction row containing 'units' and 'unit_price' keys.
    Returns:
        list: A new list of dictionaries with the 'revenue' field added to each row.
    Example:
        >>> apply_revenue([{'units': 5, 'unit_price': 10.0}, {'units': 3, 'unit_price': 20.0}])
        [{'units': 5, 'unit_price': 10.0, 'revenue': 50.0}, {'units': 3, 'unit_price': 20.0, 'revenue': 60.0}]
    """
    if "units" not in row or "unit_price" not in row:
        raise KeyError("Row must contain both 'units' and 'unit_price' keys.")

    units = row["units"]
    price = row["unit_price"]

    if not isinstance(units, (int, float)) or not isinstance(price, (int, float)):
        raise TypeError("'units' and 'unit_price' must be numeric")

    new_row = row.copy()
    new_row["revenue"] = units * price

    return new_row

def apply_revenue(data):
    """
    Applies the compute_revenue function to a list of data.

    This function takes a list of data points and computes the revenue for each
    data point using the compute_revenue function. It returns a list of computed
    revenue values.

    Parameters:
    data (list): A list of data points for which revenue needs to be computed.

    Returns:
    list: A list containing the computed revenue for each data point.
    """
    transformed = []

    for row in data:
        transformed.append(compute_revenue(row))

    return transformed