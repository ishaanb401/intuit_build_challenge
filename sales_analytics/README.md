# Sales Stream Analysis – Functional Programming in Python

This project demonstrates functional programming and stream-based data processing in Python using CSV sales data.

### Features

- Functional map/filter/reduce patterns
- Lambda expressions
- Data aggregation (sum, average)
- Grouping (region, product, salesperson)
- Modular design for employer readiness
- Automated pytest test suite

### Installation

```bash
pip install -r requirements.txt
```

### Run the Program

```bash
python src/main.py
```

### Example Output

=== Sales Stream Analysis ===

Total Revenue: $154,230.50
Average Revenue per Sale: $482.30

Revenue by Product:
{
"Laptop": 42000,
"Desktop": 31000,
"Monitor": 22000,
"Tablet": 5900
}

Revenue by Region:
{
"North": 52000,
"South": 47000,
"West": 33000,
"East": 22000
}

Top Salesperson:
Alicia — $48,900

### Running Tests

```bash
pytest -v
```
