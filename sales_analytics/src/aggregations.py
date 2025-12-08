from functools import reduce

def total_revenue(data):
    """
    Calculate the total revenue from a list of data entries.

    This function takes a list of dictionaries, where each dictionary 
    represents a data entry containing a "revenue" key. It uses the 
    `reduce` function to accumulate the total revenue by summing the 
    values associated with the "revenue" key in each dictionary.

    Parameters:
    data (list of dict): A list of dictionaries, each containing a 
                         "revenue" key with a numeric value.

    Returns:
    float: The total revenue calculated from the provided data.

    Example:
    >>> sales_data = [{"revenue": 100}, {"revenue": 200}, {"revenue": 300}]
    >>> total_revenue(sales_data)
    600
    """
    return reduce(lambda acc, row: acc + row["revenue"], data, 0)

def total_units(data):
    """
    Calculate the total number of units from the provided data.

    This function takes a list of dictionaries, where each dictionary 
    represents a row of data containing a key "units". It uses the 
    `reduce` function to accumulate the total number of units across 
    all rows.

    Parameters:
    data (list of dict): A list of dictionaries, each containing a 
                         key "units" with an integer value.

    Returns:
    int: The total number of units summed from all rows in the data.

    Example:
    >>> sales_data = [{"units": 10}, {"units": 5}, {"units": 3}]
    >>> total_units(sales_data)
    18
    """
    return reduce(lambda acc, row: acc + row["units"], data, 0)

def average_order_value(data):
    """
    Calculate the average order value from the provided sales data.

    This function computes the average order value by dividing the total revenue
    by the number of orders. If there are no orders, it returns 0 to avoid 
    division by zero.

    Parameters:
    data (list): A list of sales data entries, where each entry represents an order.

    Returns:
    float: The average order value, or 0 if there are no orders.
    """
    total = total_revenue(data)
    count = len(data)
    return total / count if count else 0