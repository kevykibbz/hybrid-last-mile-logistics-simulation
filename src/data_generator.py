"""
data_generator.py
Generates synthetic data for the urban logistics simulation.
"""

import random
import numpy as np


def generate_facilities():
    """
    Generate facility data for the logistics network.
    Returns a dictionary containing warehouse, micro-hubs, and customer locations.
    """
    facilities = {
        'warehouse': {'id': 'WH-1', 'name': 'Central Warehouse', 'x': 50, 'y': 50},
        'micro_hubs': [
            {'id': 'MH-1', 'name': 'Micro-Hub 1', 'x': 30, 'y': 70},
            {'id': 'MH-2', 'name': 'Micro-Hub 2', 'x': 70, 'y': 30}
        ],
        'customers': [
            {'id': f'C-{i+1}', 'name': f'Customer {i+1}', 
             'x': random.randint(10, 90), 'y': random.randint(10, 90)}
            for i in range(15)
        ]
    }
    return facilities


def calculate_distance(loc1, loc2):
    """
    Calculate Euclidean distance between two locations.
    """
    return np.sqrt((loc1['x'] - loc2['x'])**2 + (loc1['y'] - loc2['y'])**2)


def generate_distance_matrix(facilities):
    """
    Generate a distance matrix for all facilities.
    Returns a dictionary with distances between all locations.
    """
    distances = {}
    
    # Warehouse to micro-hubs
    for mh in facilities['micro_hubs']:
        key = (facilities['warehouse']['id'], mh['id'])
        distances[key] = calculate_distance(facilities['warehouse'], mh)
    
    # Micro-hubs to customers
    for mh in facilities['micro_hubs']:
        for customer in facilities['customers']:
            key = (mh['id'], customer['id'])
            distances[key] = calculate_distance(mh, customer)
    
    # Customers to customers (for routing between customers)
    for i, c1 in enumerate(facilities['customers']):
        for c2 in facilities['customers'][i+1:]:
            key = (c1['id'], c2['id'])
            distances[key] = calculate_distance(c1, c2)
            # Add reverse direction
            distances[(c2['id'], c1['id'])] = distances[key]
    
    return distances


def generate_orders(num_orders, simulation_duration, facilities):
    """
    Generate synthetic order data with arrival times and customer assignments.
    
    Args:
        num_orders: Number of orders to generate
        simulation_duration: Total simulation time in hours
        facilities: Facility data dictionary
        
    Returns:
        List of order dictionaries
    """
    orders = []
    customers = facilities['customers']
    
    for i in range(num_orders):
        # Generate arrival time (exponential distribution for realism)
        arrival_time = random.expovariate(num_orders / simulation_duration)
        arrival_time = min(arrival_time, simulation_duration)  # Cap at simulation duration
        
        # Assign to random customer
        customer = random.choice(customers)
        
        # Assign to random micro-hub (simplified allocation)
        micro_hub = random.choice(facilities['micro_hubs'])
        
        order = {
            'id': f'ORD-{i+1:04d}',
            'arrival_time': arrival_time,
            'customer_id': customer['id'],
            'micro_hub_id': micro_hub['id'],
            'status': 'pending'
        }
        orders.append(order)
    
    # Sort by arrival time
    orders.sort(key=lambda x: x['arrival_time'])
    
    return orders


def generate_fleet():
    """
    Generate fleet configuration data.
    Returns a list of vehicle dictionaries.
    """
    vehicles = [
        {'id': f'VEH-{i+1}', 'capacity': 5, 'speed': 30}  # capacity: orders, speed: km/h
        for i in range(4)
    ]
    return vehicles


def get_scenario_config(scenario_type='normal'):
    """
    Get configuration parameters for different scenarios.
    
    Args:
        scenario_type: 'normal' or 'peak'
        
    Returns:
        Dictionary with scenario configuration
    """
    if scenario_type == 'normal':
        config = {
            'name': 'Scenario A: Normal Day',
            'num_orders': 60,
            'simulation_duration': 8,  # hours
            'delivery_time_threshold': 1.5  # hours - threshold for delayed orders
        }
    elif scenario_type == 'peak':
        config = {
            'name': 'Scenario B: Peak Demand Day',
            'num_orders': 105,  # 75% increase
            'simulation_duration': 8,  # hours
            'delivery_time_threshold': 1.5  # hours
        }
    else:
        raise ValueError(f"Unknown scenario type: {scenario_type}")
    
    return config


if __name__ == '__main__':
    # Test data generation
    print("Generating test data...")
    
    facilities = generate_facilities()
    print(f"Facilities: 1 warehouse, {len(facilities['micro_hubs'])} micro-hubs, "
          f"{len(facilities['customers'])} customers")
    
    distances = generate_distance_matrix(facilities)
    print(f"Distance matrix: {len(distances)} routes")
    
    fleet = generate_fleet()
    print(f"Fleet: {len(fleet)} vehicles")
    
    config = get_scenario_config('normal')
    orders = generate_orders(config['num_orders'], config['simulation_duration'], facilities)
    print(f"Orders (Normal): {len(orders)}")
    
    config_peak = get_scenario_config('peak')
    orders_peak = generate_orders(config_peak['num_orders'], config_peak['simulation_duration'], facilities)
    print(f"Orders (Peak): {len(orders_peak)}")
    
    print("\nData generation successful!")
