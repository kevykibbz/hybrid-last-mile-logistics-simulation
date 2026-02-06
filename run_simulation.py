"""
run_simulation.py
Main runner script to execute the complete simulation and generate all outputs.
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from simulation import run_both_scenarios
from plots import generate_all_visualizations
from data_generator import generate_facilities


def main():
    """
    Main execution function.
    Runs both scenarios and generates all visualizations and reports.
    """
    print("="*70)
    print("HYBRID LAST-MILE LOGISTICS SIMULATION")
    print("="*70)
    print("\nThis simulation will:")
    print("1. Run Normal Day scenario (60 orders)")
    print("2. Run Peak Day scenario (105 orders)")
    print("3. Generate comparison metrics")
    print("4. Create visualizations and charts")
    print("5. Save results to outputs/ directory")
    print("\n" + "="*70)
    
    input("\nPress Enter to start simulation...")
    
    try:
        # Run both scenarios
        normal_results, normal_metrics, peak_results, peak_metrics = run_both_scenarios(seed=42)
        
        # Generate facilities for network diagram
        facilities = generate_facilities()
        
        # Generate all visualizations
        generate_all_visualizations(normal_metrics, peak_metrics, facilities)
        
        print("\n" + "="*70)
        print("SUCCESS!")
        print("="*70)
        print("\nSimulation complete. Check the outputs/ directory for:")
        print("  - results_table.csv")
        print("  - vehicle_performance_table.csv")
        print("  - results_chart.png")
        print("  - vehicle_performance.png")
        print("  - network_diagram.png")
        print("\n" + "="*70)
        
    except Exception as e:
        print("\n" + "="*70)
        print("ERROR!")
        print("="*70)
        print(f"\nAn error occurred: {str(e)}")
        print("\nPlease check that all required packages are installed:")
        print("  pip install -r requirements.txt")
        print("\n" + "="*70)
        sys.exit(1)


if __name__ == '__main__':
    main()
