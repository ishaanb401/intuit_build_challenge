import csv

def load_sales_data(path):
    """
    Load sales data from a CSV file and return it as a list of dictionaries.

    Each dictionary contains the following keys:
        - "date": The date of the sale (string).
        - "region": The region where the sale occurred (string).
        - "salesperson": The name of the salesperson (string).
        - "product": The product sold (string).
        - "units": The number of units sold (int).
        - "unit_price": The price per unit (float).

    Args:
        path (str): The file path to the CSV file containing sales data.

    Returns:
        List[Dict[str, Union[str, int, float]]]: A list of dictionaries representing the sales data.

    Raises:
        FileNotFoundError: If the specified file does not exist.
        ValueError: If there are issues with converting units or unit_price to the correct types.
    """
    with open(path, "r", newline="") as file:
        reader = csv.DictReader(file)
        return list(map(lambda row: {
            "date": row["date"],
            "region": row["region"],
            "salesperson": row["salesperson"],
            "product": row["product"],
            "units": int(row["units"]),
            "unit_price": float(row["unit_price"])
        }, reader))
