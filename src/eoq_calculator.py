import numpy as np
from config import ORDERING_COST, HOLDING_COST_PERCENTAGE

def calculate_eoq(annual_demand, unit_cost):
    """Calculate Economic Order Quantity"""
    holding_cost = unit_cost * HOLDING_COST_PERCENTAGE
    eoq = np.sqrt((2 * annual_demand * ORDERING_COST) / holding_cost)
    return eoq

def calculate_reorder_point(daily_demand, lead_time, safety_stock):
    """Calculate Reorder Point"""
    return (daily_demand * lead_time) + safety_stock