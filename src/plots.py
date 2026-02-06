"""
plots.py
Visualization functions for simulation results.
"""

import matplotlib.pyplot as plt
import numpy as np
from metrics import create_results_table, create_vehicle_comparison_table
import os


def plot_comparison_bar_chart(normal_metrics, peak_metrics, output_path='../outputs/results_chart.png'):
    """
    Create a bar chart comparing key metrics between normal and peak scenarios.
    
    Args:
        normal_metrics: Metrics dictionary from normal scenario
        peak_metrics: Metrics dictionary from peak scenario
        output_path: Path to save the chart
    """
    # Prepare data
    metrics_labels = ['Avg Delivery\nTime (hours)', 'Delayed\nOrders (%)', 'Completion\nRate (%)']
    normal_values = [
        normal_metrics['avg_delivery_time'],
        normal_metrics['delayed_percentage'],
        normal_metrics['completion_rate']
    ]
    peak_values = [
        peak_metrics['avg_delivery_time'],
        peak_metrics['delayed_percentage'],
        peak_metrics['completion_rate']
    ]
    
    # Set up bar positions
    x = np.arange(len(metrics_labels))
    width = 0.35
    
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Create bars
    bars1 = ax.bar(x - width/2, normal_values, width, label='Normal Day', color='#2E86AB')
    bars2 = ax.bar(x + width/2, peak_values, width, label='Peak Day', color='#A23B72')
    
    # Customize chart
    ax.set_xlabel('Metrics', fontsize=12, fontweight='bold')
    ax.set_ylabel('Value', fontsize=12, fontweight='bold')
    ax.set_title('Performance Comparison: Normal vs Peak Demand', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_xticks(x)
    ax.set_xticklabels(metrics_labels)
    ax.legend(fontsize=10)
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    
    # Add value labels on bars
    def add_value_labels(bars):
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}',
                   ha='center', va='bottom', fontsize=9)
    
    add_value_labels(bars1)
    add_value_labels(bars2)
    
    # Adjust layout
    plt.tight_layout()
    
    # Save figure
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Chart saved to: {output_path}")
    
    # Show plot
    plt.show()


def plot_vehicle_performance(normal_metrics, peak_metrics, output_path='../outputs/vehicle_performance.png'):
    """
    Create a bar chart showing orders delivered per vehicle in both scenarios.
    
    Args:
        normal_metrics: Metrics dictionary from normal scenario
        peak_metrics: Metrics dictionary from peak scenario
        output_path: Path to save the chart
    """
    # Get vehicle data
    vehicles = list(normal_metrics['orders_per_vehicle'].keys())
    normal_orders = [normal_metrics['orders_per_vehicle'][v] for v in vehicles]
    peak_orders = [peak_metrics['orders_per_vehicle'][v] for v in vehicles]
    
    # Set up bar positions
    x = np.arange(len(vehicles))
    width = 0.35
    
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Create bars
    bars1 = ax.bar(x - width/2, normal_orders, width, label='Normal Day', color='#06A77D')
    bars2 = ax.bar(x + width/2, peak_orders, width, label='Peak Day', color='#D7263D')
    
    # Customize chart
    ax.set_xlabel('Vehicle', fontsize=12, fontweight='bold')
    ax.set_ylabel('Orders Delivered', fontsize=12, fontweight='bold')
    ax.set_title('Vehicle Performance Comparison', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_xticks(x)
    ax.set_xticklabels(vehicles)
    ax.legend(fontsize=10)
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    
    # Add value labels on bars
    def add_value_labels(bars):
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}',
                   ha='center', va='bottom', fontsize=9)
    
    add_value_labels(bars1)
    add_value_labels(bars2)
    
    # Adjust layout
    plt.tight_layout()
    
    # Save figure
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Vehicle performance chart saved to: {output_path}")
    
    # Show plot
    plt.show()


def plot_network_diagram(facilities, output_path='../outputs/network_diagram.png'):
    """
    Create a simple network diagram showing the logistics infrastructure.
    
    Args:
        facilities: Facilities dictionary from data_generator
        output_path: Path to save the diagram
    """
    fig, ax = plt.subplots(figsize=(12, 10))
    
    # Plot warehouse
    wh = facilities['warehouse']
    ax.plot(wh['x'], wh['y'], marker='s', markersize=20, color='#FF6B6B', 
            label='Warehouse', zorder=3)
    ax.text(wh['x'], wh['y']-5, wh['name'], ha='center', fontweight='bold', fontsize=10)
    
    # Plot micro-hubs
    for mh in facilities['micro_hubs']:
        ax.plot(mh['x'], mh['y'], marker='D', markersize=15, color='#4ECDC4', 
                label='Micro-Hub' if mh == facilities['micro_hubs'][0] else '', zorder=3)
        ax.text(mh['x'], mh['y']-5, mh['name'], ha='center', fontweight='bold', fontsize=9)
        
        # Draw line from warehouse to micro-hub
        ax.plot([wh['x'], mh['x']], [wh['y'], mh['y']], 
                'k--', alpha=0.3, linewidth=1, zorder=1)
    
    # Plot customers
    for i, customer in enumerate(facilities['customers']):
        ax.plot(customer['x'], customer['y'], marker='o', markersize=8, color='#95E1D3',
                label='Customers' if i == 0 else '', zorder=2)
        ax.text(customer['x']+2, customer['y']+2, customer['id'], 
                ha='left', fontsize=7, alpha=0.7)
    
    # Customize plot
    ax.set_xlabel('X Coordinate', fontsize=12, fontweight='bold')
    ax.set_ylabel('Y Coordinate', fontsize=12, fontweight='bold')
    ax.set_title('Urban Logistics Network Topology', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.legend(loc='upper right', fontsize=10)
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    
    # Equal aspect ratio
    ax.set_aspect('equal')
    
    # Adjust layout
    plt.tight_layout()
    
    # Save figure
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Network diagram saved to: {output_path}")
    
    # Show plot
    plt.show()


def save_results_table(normal_metrics, peak_metrics, output_path='../outputs/results_table.csv'):
    """
    Save comparison results to a CSV file.
    
    Args:
        normal_metrics: Metrics dictionary from normal scenario
        peak_metrics: Metrics dictionary from peak scenario
        output_path: Path to save the CSV file
    """
    # Create results table
    results_df = create_results_table(normal_metrics, peak_metrics)
    
    # Save to CSV
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    results_df.to_csv(output_path, index=False)
    print(f"Results table saved to: {output_path}")
    
    # Also create and save vehicle comparison table
    vehicle_path = output_path.replace('results_table.csv', 'vehicle_performance_table.csv')
    vehicle_df = create_vehicle_comparison_table(normal_metrics, peak_metrics)
    vehicle_df.to_csv(vehicle_path, index=False)
    print(f"Vehicle performance table saved to: {vehicle_path}")
    
    return results_df


def generate_all_visualizations(normal_metrics, peak_metrics, facilities):
    """
    Generate all visualizations and save results.
    
    Args:
        normal_metrics: Metrics from normal scenario
        peak_metrics: Metrics from peak scenario
        facilities: Facilities dictionary
    """
    print("\n" + "="*60)
    print("GENERATING VISUALIZATIONS")
    print("="*60)
    
    # Save results table
    save_results_table(normal_metrics, peak_metrics)
    
    # Generate charts
    plot_comparison_bar_chart(normal_metrics, peak_metrics)
    plot_vehicle_performance(normal_metrics, peak_metrics)
    plot_network_diagram(facilities)
    
    print("\n" + "="*60)
    print("ALL VISUALIZATIONS GENERATED SUCCESSFULLY")
    print("="*60)


if __name__ == '__main__':
    # Test visualization with dummy data
    from data_generator import generate_facilities
    
    print("Testing visualization module...")
    
    # Dummy metrics
    normal_metrics = {
        'scenario': 'Normal Day',
        'total_orders': 60,
        'completed_orders': 58,
        'completion_rate': 96.7,
        'avg_delivery_time': 1.2,
        'delayed_percentage': 15.5,
        'orders_per_vehicle': {'VEH-1': 15, 'VEH-2': 14, 'VEH-3': 15, 'VEH-4': 14},
        'total_vehicles': 4
    }
    
    peak_metrics = {
        'scenario': 'Peak Day',
        'total_orders': 105,
        'completed_orders': 98,
        'completion_rate': 93.3,
        'avg_delivery_time': 1.8,
        'delayed_percentage': 32.7,
        'orders_per_vehicle': {'VEH-1': 25, 'VEH-2': 24, 'VEH-3': 25, 'VEH-4': 24},
        'total_vehicles': 4
    }
    
    facilities = generate_facilities()
    
    generate_all_visualizations(normal_metrics, peak_metrics, facilities)
    
    print("\nVisualization module test successful!")
