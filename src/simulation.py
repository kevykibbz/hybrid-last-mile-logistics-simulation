"""
simulation.py
Main simulation logic combining Discrete Event Simulation (DES) and Agent-Based Modelling (ABM).
"""

import simpy
import random
from data_generator import (
    generate_facilities, 
    generate_distance_matrix, 
    generate_orders, 
    generate_fleet,
    get_scenario_config
)
from metrics import generate_metrics_summary, print_metrics_summary


class Warehouse:
    """Represents the central warehouse in the logistics network."""
    
    def __init__(self, env, facility_data):
        self.env = env
        self.data = facility_data
        self.processing_time = 0.1  # hours to process an order


class MicroHub:
    """Represents a micro-hub facility with queuing capability."""
    
    def __init__(self, env, facility_data):
        self.env = env
        self.data = facility_data
        self.queue = simpy.Store(env)  # Queue for orders waiting at this hub
        self.processing_time = 0.05  # hours to process an order
        

class DeliveryVehicle:
    """
    Agent-based vehicle that autonomously picks up and delivers orders.
    Represents the ABM component of the hybrid simulation.
    """
    
    def __init__(self, env, vehicle_data, micro_hubs, customers, distances, warehouse):
        self.env = env
        self.data = vehicle_data
        self.id = vehicle_data['id']
        self.capacity = vehicle_data['capacity']
        self.speed = vehicle_data['speed']  # km/h
        
        self.micro_hubs = micro_hubs
        self.customers = customers
        self.distances = distances
        self.warehouse = warehouse
        
        self.current_location = warehouse.data['id']
        self.current_load = []
        self.orders_delivered = 0
        self.total_distance = 0
        
        # Start the vehicle's autonomous behavior
        self.action = env.process(self.run())
    
    def run(self):
        """Main vehicle behavior loop - autonomous agent operation."""
        while True:
            # Check all micro-hubs for orders to pick up
            available_orders = []
            for hub in self.micro_hubs.values():
                if len(hub.queue.items) > 0:
                    available_orders.append(hub)
            
            if not available_orders:
                # No orders available, wait before checking again
                yield self.env.timeout(0.1)
                continue
            
            # Select a micro-hub to visit (simple: choose first available)
            target_hub = available_orders[0]
            
            # Travel to micro-hub
            travel_time = self.travel_to(target_hub.data['id'])
            yield self.env.timeout(travel_time)
            
            # Pick up orders up to capacity
            while len(self.current_load) < self.capacity and len(target_hub.queue.items) > 0:
                order = yield target_hub.queue.get()
                self.current_load.append(order)
            
            # If we have orders, deliver them
            if self.current_load:
                yield self.env.process(self.deliver_orders())
    
    def travel_to(self, destination_id):
        """
        Calculate travel time to a destination.
        
        Args:
            destination_id: ID of the destination facility
            
        Returns:
            Travel time in hours
        """
        # Get distance
        route_key = (self.current_location, destination_id)
        reverse_key = (destination_id, self.current_location)
        
        if route_key in self.distances:
            distance = self.distances[route_key]
        elif reverse_key in self.distances:
            distance = self.distances[reverse_key]
        else:
            # If exact route not in matrix, estimate
            distance = 10  # Default distance
        
        self.total_distance += distance
        self.current_location = destination_id
        
        # Convert distance to travel time (distance is in abstract units, treat as km)
        travel_time = distance / self.speed
        return travel_time
    
    def deliver_orders(self):
        """Deliver all orders in the current load."""
        # Create route: visit each customer
        for order in self.current_load:
            # Travel to customer
            travel_time = self.travel_to(order['customer_id'])
            yield self.env.timeout(travel_time)
            
            # Deliver order
            delivery_time = 0.05  # Time to hand over package
            yield self.env.timeout(delivery_time)
            
            # Mark order as delivered
            order['status'] = 'delivered'
            order['delivery_time'] = self.env.now - order['arrival_time']
            order['delivered_by'] = self.id
            
            self.orders_delivered += 1
        
        # Clear load
        self.current_load = []


class LogisticsSimulation:
    """Main simulation controller combining DES and ABM."""
    
    def __init__(self, scenario_type='normal', seed=42):
        """
        Initialize the simulation.
        
        Args:
            scenario_type: 'normal' or 'peak'
            seed: Random seed for reproducibility
        """
        random.seed(seed)
        
        # Get scenario configuration
        self.config = get_scenario_config(scenario_type)
        self.scenario_type = scenario_type
        
        # Create SimPy environment (DES core)
        self.env = simpy.Environment()
        
        # Generate data
        self.facilities = generate_facilities()
        self.distances = generate_distance_matrix(self.facilities)
        self.fleet_data = generate_fleet()
        self.orders = generate_orders(
            self.config['num_orders'],
            self.config['simulation_duration'],
            self.facilities
        )
        
        # Create simulation entities
        self.warehouse = Warehouse(self.env, self.facilities['warehouse'])
        
        self.micro_hubs = {}
        for hub_data in self.facilities['micro_hubs']:
            hub = MicroHub(self.env, hub_data)
            self.micro_hubs[hub_data['id']] = hub
        
        # Customer lookup
        self.customers = {c['id']: c for c in self.facilities['customers']}
        
        # Create vehicle agents (ABM)
        self.vehicles = []
        for vehicle_data in self.fleet_data:
            vehicle = DeliveryVehicle(
                self.env,
                vehicle_data,
                self.micro_hubs,
                self.customers,
                self.distances,
                self.warehouse
            )
            self.vehicles.append(vehicle)
        
        # Start order arrival process
        self.env.process(self.order_arrival_process())
    
    def order_arrival_process(self):
        """
        DES process: Generate order arrivals according to schedule.
        This represents the discrete event component.
        """
        for order in self.orders:
            # Wait until order arrival time
            yield self.env.timeout(order['arrival_time'])
            
            # Process order at warehouse
            yield self.env.timeout(self.warehouse.processing_time)
            
            # Send order to appropriate micro-hub
            target_hub = self.micro_hubs[order['micro_hub_id']]
            yield target_hub.queue.put(order)
    
    def run(self):
        """Run the simulation."""
        print(f"\nRunning simulation: {self.config['name']}")
        print(f"Total orders: {self.config['num_orders']}")
        print(f"Duration: {self.config['simulation_duration']} hours")
        print("Simulating...")
        
        # Run simulation
        self.env.run(until=self.config['simulation_duration'])
        
        print("Simulation complete!")
        
        # Collect results
        results = self.collect_results()
        return results
    
    def collect_results(self):
        """Collect and return simulation results."""
        # Vehicle data
        vehicle_results = []
        for vehicle in self.vehicles:
            vehicle_results.append({
                'id': vehicle.id,
                'orders_delivered': vehicle.orders_delivered,
                'total_distance': vehicle.total_distance
            })
        
        # Order data
        order_results = []
        for order in self.orders:
            order_results.append({
                'id': order['id'],
                'arrival_time': order['arrival_time'],
                'customer_id': order['customer_id'],
                'status': order['status'],
                'delivery_time': order.get('delivery_time', None),
                'delivered_by': order.get('delivered_by', None)
            })
        
        results = {
            'scenario': self.config['name'],
            'orders': order_results,
            'vehicles': vehicle_results,
            'config': self.config
        }
        
        return results


def run_scenario(scenario_type='normal', seed=42):
    """
    Run a single scenario simulation.
    
    Args:
        scenario_type: 'normal' or 'peak'
        seed: Random seed for reproducibility
        
    Returns:
        Simulation results and metrics
    """
    sim = LogisticsSimulation(scenario_type=scenario_type, seed=seed)
    results = sim.run()
    
    # Calculate metrics
    config = get_scenario_config(scenario_type)
    metrics = generate_metrics_summary(
        results,
        config['name'],
        config['delivery_time_threshold']
    )
    
    print_metrics_summary(metrics)
    
    return results, metrics


def run_both_scenarios(seed=42):
    """
    Run both normal and peak scenarios for comparison.
    
    Args:
        seed: Random seed for reproducibility
        
    Returns:
        Tuple of (normal_results, normal_metrics, peak_results, peak_metrics)
    """
    print("="*70)
    print("HYBRID LOGISTICS SIMULATION")
    print("Combining Discrete Event Simulation (DES) and Agent-Based Modelling (ABM)")
    print("="*70)
    
    # Run normal scenario
    normal_results, normal_metrics = run_scenario('normal', seed)
    
    # Run peak scenario
    peak_results, peak_metrics = run_scenario('peak', seed)
    
    return normal_results, normal_metrics, peak_results, peak_metrics


if __name__ == '__main__':
    # Run simulation
    normal_results, normal_metrics, peak_results, peak_metrics = run_both_scenarios(seed=42)
    
    print("\n" + "="*70)
    print("SIMULATION COMPLETE - Results saved to outputs directory")
    print("="*70)
