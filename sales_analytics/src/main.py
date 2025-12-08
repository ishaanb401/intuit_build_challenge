from loader import load_sales_data
from transformations import apply_revenue
from aggregations import total_revenue, total_units, average_order_value
from groupings import revenue_by_group
import json
import os

def main():
    path = os.path.join("data", "sales.csv")
    data = load_sales_data(path)

    data_with_revenue = apply_revenue(data)

    results = {
        "total_revenue": total_revenue(data_with_revenue),
        "total_units": total_units(data_with_revenue),
        "average_order_value": average_order_value(data_with_revenue),
        "revenue_by_region": revenue_by_group(data_with_revenue, "region"),
        "revenue_by_product": revenue_by_group(data_with_revenue, "product"),
    }

    print(json.dumps(results, indent=4))

    with open(os.path.join("output", "results.json"), "w") as f:
        json.dump(results, f, indent=4)

if __name__ == "__main__":
    main()
