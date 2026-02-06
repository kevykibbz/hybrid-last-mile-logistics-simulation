"""
main.py
Integrated script to run simulation and generate all outputs.
Run this from the src/ directory.
"""

from simulation import run_both_scenarios
from plots import generate_all_visualizations
from data_generator import generate_facilities


if __name__ == '__main__':
    print("\n" + "="*70)
    print("HYBRID LOGISTICS SIMULATION - INTEGRATED RUN")
    print("="*70)
    
    # Run both scenarios
    print("\nStep 1: Running simulations...")
    normal_results, normal_metrics, peak_results, peak_metrics = run_both_scenarios(seed=42)
    
    # Generate facilities for visualization
    print("\nStep 2: Preparing visualization data...")
    facilities = generate_facilities()
    
    # Generate all visualizations
    print("\nStep 3: Creating visualizations...")
    generate_all_visualizations(normal_metrics, peak_metrics, facilities)
    
    print("\n" + "="*70)
    print("COMPLETE!")
    print("="*70)
    print("\nAll outputs have been saved to the outputs/ directory.")
    print("\n" + "="*70)
