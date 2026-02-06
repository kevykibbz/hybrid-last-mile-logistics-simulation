# Hybrid Simulation of Urban Last-Mile Logistics under Peak Demand

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![SimPy](https://img.shields.io/badge/SimPy-4.0%2B-green)](https://simpy.readthedocs.io/)
[![Code style: PEP8](https://img.shields.io/badge/code%20style-PEP8-orange.svg)](https://www.python.org/dev/peps/pep-0008/)
[![Tests](https://github.com/yourusername/hybrid-logistics-simulation/workflows/Python%20Simulation%20Tests/badge.svg)](https://github.com/yourusername/hybrid-logistics-simulation/actions)

A Python-based hybrid simulation combining **Discrete Event Simulation (DES)** and **Agent-Based Modelling (ABM)** to model urban last-mile logistics operations during normal and peak demand periods.

> 🎓 **Academic Project**: Developed for Advanced Simulation Techniques course (BSc Computer Science and Digitisation)

## Project Overview

This simulation models an urban logistics system consisting of:
- 1 Central Warehouse
- 2 Micro-Hubs
- 15 Customer Locations
- 4 Delivery Vehicles

Orders flow from **Warehouse → Micro-Hubs → Customers**, with vehicles acting as autonomous agents that pick up and deliver orders subject to capacity constraints.

### Simulation Techniques

**Discrete Event Simulation (DES):**
- Order arrival events
- Queuing at facilities
- Processing times
- Delivery completion tracking

**Agent-Based Modelling (ABM):**
- Vehicles as autonomous agents
- Dynamic route selection
- Capacity-constrained behavior
- Independent decision-making

## Requirements

### Python Version
- Python 3.8 or higher

### Required Packages
```
simpy>=4.0.0
numpy>=1.20.0
pandas>=1.3.0
matplotlib>=3.4.0
```

## Installation

1. **Clone or download this project**

2. **Install required packages:**
   ```bash
   pip install simpy numpy pandas matplotlib
   ```

   Or use the requirements file (if provided):
   ```bash
   pip install -r requirements.txt
   ```

## Project Structure

```
Hybrid_Last_Mile_Logistics_Simulation/
│
├── report/
│   └── (Final report document - to be added)
│
├── src/
│   ├── simulation.py         # Main simulation logic
│   ├── data_generator.py     # Synthetic data generation
│   ├── metrics.py            # Performance metrics calculation
│   └── plots.py              # Visualization functions
│
├── outputs/
│   ├── results_table.csv     # (Generated after run)
│   ├── vehicle_performance_table.csv
│   ├── results_chart.png
│   ├── vehicle_performance.png
│   └── network_diagram.png
│
├── README.md
├── PROJECT_OVERVIEW_AND_PLAN.md
└── COPILOT_PROMPT.txt
```

## Usage

### Quick Start - Run Everything

To run both scenarios and generate all outputs:

```bash
cd src
python simulation.py && python plots.py
```

### Step-by-Step Execution

1. **Run the simulation:**
   ```bash
   cd src
   python simulation.py
   ```
   
   This will:
   - Run both Normal Day and Peak Day scenarios
   - Display metrics in the console
   - Return results that can be used for visualization

2. **Generate visualizations:**
   ```bash
   python plots.py
   ```
   
   This will create:
   - Comparison bar chart
   - Vehicle performance chart
   - Network topology diagram
   - CSV results tables

### Running Individual Components

**Test data generation:**
```bash
python data_generator.py
```

**Test metrics calculation:**
```bash
python metrics.py
```

**Test plotting (requires dummy data):**
```bash
python plots.py
```

## Scenarios

### Scenario A: Normal Day
- **Orders:** 60
- **Simulation Duration:** 8 hours
- **Delivery Threshold:** 1.5 hours

### Scenario B: Peak Demand Day
- **Orders:** 105 (+75% increase)
- **Simulation Duration:** 8 hours
- **Delivery Threshold:** 1.5 hours

## Key Metrics

The simulation tracks and reports:

1. **Average Delivery Time** - Mean time from order arrival to customer delivery
2. **Orders Delivered per Vehicle** - Load distribution across the fleet
3. **Percentage of Delayed Orders** - Orders exceeding the 1.5-hour threshold
4. **Completion Rate** - Percentage of orders successfully delivered

## Output Files

After running the simulation, check the `outputs/` directory:

1. **results_table.csv** - Comparison of key metrics between scenarios
2. **vehicle_performance_table.csv** - Detailed vehicle performance data
3. **results_chart.png** - Bar chart comparing performance metrics
4. **vehicle_performance.png** - Vehicle workload comparison
5. **network_diagram.png** - Visualization of the logistics network topology

## Customization

### Modify Scenario Parameters

Edit values in `data_generator.py`, function `get_scenario_config()`:
```python
def get_scenario_config(scenario_type='normal'):
    if scenario_type == 'normal':
        config = {
            'num_orders': 60,  # Change number of orders
            'simulation_duration': 8,  # Change duration
            'delivery_time_threshold': 1.5  # Change threshold
        }
    # ...
```

### Adjust Fleet Configuration

Edit `generate_fleet()` in `data_generator.py`:
```python
def generate_fleet():
    vehicles = [
        {'id': f'VEH-{i+1}', 'capacity': 5, 'speed': 30}
        for i in range(4)  # Change number of vehicles
    ]
    # Modify 'capacity' or 'speed' as needed
```

### Change Network Topology

Edit `generate_facilities()` in `data_generator.py` to adjust:
- Number of micro-hubs
- Number of customers
- Facility locations

## Validation

The simulation includes several validation mechanisms:
- Random seed for reproducibility (default: 42)
- Order arrival times sorted chronologically
- Vehicle capacity constraints enforced
- Distance calculations based on Euclidean distance
- Status tracking for all orders

## Academic Context

This project is part of an Advanced Simulation Techniques assignment for the BSc Computer Science and Digitisation programme. It demonstrates:
- Hybrid simulation methodology
- System performance analysis under varying loads
- Congestion and resource utilization evaluation
- Comparative scenario analysis

## Known Limitations

- Uses simplified abstract distance units (not real road networks)
- Vehicle routing is basic (first-available micro-hub selection)
- No dynamic traffic conditions
- Simplified processing times at facilities
- No prioritization of urgent orders

## Troubleshooting

**Import Error for SimPy:**
```bash
pip install --upgrade simpy
```

**Matplotlib Display Issues:**
- Ensure your environment supports graphical output
- Use `plt.savefig()` instead of `plt.show()` for headless environments

**Path Issues:**
- Ensure you run commands from the correct directory
- Use absolute paths if relative paths cause issues

## Future Enhancements

Potential improvements for extended work:
- Real-world map integration (e.g., OpenStreetMap)
- More sophisticated routing algorithms
- Dynamic demand forecasting
- Multi-objective optimization
- Battery/fuel constraints for vehicles
- Time windows for deliveries

## Authors

Anandhu - BSc Computer Science and Digitisation

## License

This project is created for academic purposes.

## Acknowledgments

- SimPy documentation: https://simpy.readthedocs.io/
- Matplotlib documentation: https://matplotlib.org/
- Pandas documentation: https://pandas.pydata.org/

---

**Last Updated:** February 2026
