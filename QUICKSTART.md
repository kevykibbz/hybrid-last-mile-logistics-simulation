# Quick Start Guide

## Getting Started in 3 Easy Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Simulation
Choose one of these methods:

**Option A - Use the main runner (easiest):**
```bash
python run_simulation.py
```

**Option B - Run from src directory:**
```bash
cd src
python main.py
```

**Option C - Run step by step:**
```bash
cd src
python simulation.py
python plots.py
```

### Step 3: View Results
Check the `outputs/` directory for:
- CSV tables with metrics
- PNG charts comparing scenarios
- Network topology diagram

## What Gets Generated

### Console Output
- Real-time simulation progress
- Detailed metrics for both scenarios
- Summary statistics

### Files in outputs/
- `results_table.csv` - Main comparison table
- `vehicle_performance_table.csv` - Per-vehicle statistics
- `results_chart.png` - Performance comparison chart
- `vehicle_performance.png` - Vehicle workload chart
- `network_diagram.png` - Network topology visualization

## Troubleshooting

**Problem:** ModuleNotFoundError for simpy/numpy/pandas/matplotlib
**Solution:** 
```bash
pip install simpy numpy pandas matplotlib
```

**Problem:** No displays found (Linux/SSH)
**Solution:** The simulation saves files automatically, charts will be saved even if display fails

**Problem:** Permission denied when saving files
**Solution:** Ensure you have write permissions in the project directory

## Need Help?

See the full [README.md](README.md) for detailed documentation.

## Quick Test

To verify everything works:
```bash
cd src
python data_generator.py
```

If this runs without errors, you're ready to run the full simulation!
