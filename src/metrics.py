"""
metrics.py
Functions to calculate and analyse simulation metrics.
"""

import pandas as pd
import numpy as np


def calculate_average_delivery_time(results):
    """
    Calculate the average delivery time across all completed orders.
    
    Args:
        results: Dictionary with simulation results
        
    Returns:
        Average delivery time in hours
    """
    completed_orders = [order for order in results['orders'] if order['status'] == 'delivered']
    
    if not completed_orders:
        return 0.0
    
    delivery_times = [order['delivery_time'] for order in completed_orders]
    return np.mean(delivery_times)


def calculate_orders_per_vehicle(results):
    """
    Calculate the number of orders delivered by each vehicle.
    
    Args:
        results: Dictionary with simulation results
        
    Returns:
        Dictionary mapping vehicle IDs to order counts
    """
    vehicle_counts = {}
    
    for vehicle in results['vehicles']:
        vehicle_counts[vehicle['id']] = vehicle['orders_delivered']
    
    return vehicle_counts


def calculate_delayed_percentage(results, threshold):
    """
    Calculate the percentage of orders delivered after the threshold time.
    
    Args:
        results: Dictionary with simulation results
        threshold: Delivery time threshold in hours
        
    Returns:
        Percentage of delayed orders
    """
    completed_orders = [order for order in results['orders'] if order['status'] == 'delivered']
    
    if not completed_orders:
        return 0.0
    
    delayed_orders = [order for order in completed_orders if order['delivery_time'] > threshold]
    
    percentage = (len(delayed_orders) / len(completed_orders)) * 100
    return percentage


def generate_metrics_summary(results, scenario_name, threshold):
    """
    Generate a comprehensive metrics summary.
    
    Args:
        results: Dictionary with simulation results
        scenario_name: Name of the scenario
        threshold: Delivery time threshold for delayed orders
        
    Returns:
        Dictionary with all calculated metrics
    """
    avg_delivery_time = calculate_average_delivery_time(results)
    orders_per_vehicle = calculate_orders_per_vehicle(results)
    delayed_percentage = calculate_delayed_percentage(results, threshold)
    
    # Total orders completed
    completed_orders = sum(1 for order in results['orders'] if order['status'] == 'delivered')
    total_orders = len(results['orders'])
    
    summary = {
        'scenario': scenario_name,
        'total_orders': total_orders,
        'completed_orders': completed_orders,
        'completion_rate': (completed_orders / total_orders * 100) if total_orders > 0 else 0,
        'avg_delivery_time': avg_delivery_time,
        'delayed_percentage': delayed_percentage,
        'orders_per_vehicle': orders_per_vehicle,
        'total_vehicles': len(results['vehicles'])
    }
    
    return summary


def create_results_table(normal_metrics, peak_metrics):
    """
    Create a comparison table for both scenarios.
    
    Args:
        normal_metrics: Metrics from normal scenario
        peak_metrics: Metrics from peak scenario
        
    Returns:
        Pandas DataFrame with comparison
    """
    data = {
        'Metric': [
            'Total Orders',
            'Completed Orders',
            'Completion Rate (%)',
            'Average Delivery Time (hours)',
            'Delayed Orders (%)',
            'Total Vehicles'
        ],
        'Normal Day': [
            normal_metrics['total_orders'],
            normal_metrics['completed_orders'],
            f"{normal_metrics['completion_rate']:.1f}",
            f"{normal_metrics['avg_delivery_time']:.2f}",
            f"{normal_metrics['delayed_percentage']:.1f}",
            normal_metrics['total_vehicles']
        ],
        'Peak Day': [
            peak_metrics['total_orders'],
            peak_metrics['completed_orders'],
            f"{peak_metrics['completion_rate']:.1f}",
            f"{peak_metrics['avg_delivery_time']:.2f}",
            f"{peak_metrics['delayed_percentage']:.1f}",
            peak_metrics['total_vehicles']
        ]
    }
    
    df = pd.DataFrame(data)
    return df


def create_vehicle_comparison_table(normal_metrics, peak_metrics):
    """
    Create a detailed vehicle performance comparison table.
    
    Args:
        normal_metrics: Metrics from normal scenario
        peak_metrics: Metrics from peak scenario
        
    Returns:
        Pandas DataFrame with vehicle performance comparison
    """
    vehicles = list(normal_metrics['orders_per_vehicle'].keys())
    
    data = {
        'Vehicle ID': vehicles,
        'Orders (Normal Day)': [normal_metrics['orders_per_vehicle'][v] for v in vehicles],
        'Orders (Peak Day)': [peak_metrics['orders_per_vehicle'][v] for v in vehicles]
    }
    
    df = pd.DataFrame(data)
    
    # Add totals row
    totals = {
        'Vehicle ID': 'TOTAL',
        'Orders (Normal Day)': sum(data['Orders (Normal Day)']),
        'Orders (Peak Day)': sum(data['Orders (Peak Day)'])
    }
    df = pd.concat([df, pd.DataFrame([totals])], ignore_index=True)
    
    return df


def print_metrics_summary(metrics, title="Simulation Metrics"):
    """
    Print metrics summary to console.
    
    Args:
        metrics: Dictionary with calculated metrics
        title: Title for the summary
    """
    print(f"\n{'='*60}")
    print(f"{title}")
    print(f"{'='*60}")
    print(f"Scenario: {metrics['scenario']}")
    print(f"Total Orders: {metrics['total_orders']}")
    print(f"Completed Orders: {metrics['completed_orders']} "
          f"({metrics['completion_rate']:.1f}%)")
    print(f"Average Delivery Time: {metrics['avg_delivery_time']:.2f} hours")
    print(f"Delayed Orders (>threshold): {metrics['delayed_percentage']:.1f}%")
    print(f"\nOrders per Vehicle:")
    for vehicle_id, count in metrics['orders_per_vehicle'].items():
        print(f"  {vehicle_id}: {count} orders")
    print(f"{'='*60}\n")


if __name__ == '__main__':
    # Test metrics calculation with dummy data
    print("Testing metrics module...")
    
    # Dummy results for testing
    test_results = {
        'orders': [
            {'id': 'ORD-1', 'status': 'delivered', 'delivery_time': 1.2},
            {'id': 'ORD-2', 'status': 'delivered', 'delivery_time': 0.8},
            {'id': 'ORD-3', 'status': 'delivered', 'delivery_time': 2.1},
            {'id': 'ORD-4', 'status': 'pending', 'delivery_time': None},
        ],
        'vehicles': [
            {'id': 'VEH-1', 'orders_delivered': 2},
            {'id': 'VEH-2', 'orders_delivered': 1},
            {'id': 'VEH-3', 'orders_delivered': 0},
            {'id': 'VEH-4', 'orders_delivered': 0},
        ]
    }
    
    metrics = generate_metrics_summary(test_results, "Test Scenario", 1.5)
    print_metrics_summary(metrics)
    
    print("Metrics module test successful!")
