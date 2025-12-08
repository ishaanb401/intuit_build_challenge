"""
Sales Stream Analysis Package

Contains modules for loading CSV data, applying functional transformations,
performing aggregations, and generating grouped analytical insights.
"""

from .loader import load_sales_data
from .transformations import apply_revenue
from .aggregations import total_revenue, total_units, average_order_value
from .groupings import group_by, revenue_by_group