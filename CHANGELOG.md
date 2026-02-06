# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-02-06

### Added
- Initial release of hybrid logistics simulation
- Discrete Event Simulation (DES) implementation using SimPy
- Agent-Based Modelling (ABM) for autonomous vehicles
- Complete data generation module for synthetic networks
- Comprehensive metrics calculation and analysis
- Full visualization suite (3 charts, 2 data tables)
- Two scenario implementation (Normal and Peak demand)
- Professional documentation (README, QuickStart, Contributing)
- Academic report writing guides and analysis documents
- Automated test suite for all modules
- Requirements file for dependency management

### Features
- **Simulation Engine**: Hybrid DES+ABM architecture
- **Network Modeling**: 1 warehouse, 2 micro-hubs, 15 customers, 4 vehicles
- **Metrics Tracking**: Delivery time, completion rate, delayed orders, vehicle utilization
- **Visualizations**: Performance comparison, vehicle workload, network topology
- **Reproducibility**: Fixed random seed for consistent results
- **Modularity**: Clean separation of concerns across 5 Python modules

### Documentation
- Complete README with installation and usage instructions
- Quick start guide for rapid deployment
- Detailed simulation insights and analysis report
- Academic report writing guide with templates
- Executive summary for quick reference
- Contributing guidelines for open source collaboration

### Performance
- Simulation runs in < 5 seconds
- Handles 60-105 orders efficiently
- Generates all visualizations automatically
- Professional-quality outputs (300 DPI)

## [Unreleased]

### Planned Features
- Real-world map integration (OpenStreetMap)
- Advanced routing algorithms (VRP solvers)
- Dynamic demand forecasting
- Multi-modal transportation options
- Real-time visualization dashboard
- Extended validation against real data

### Known Issues
- Simplified geography (Euclidean distance only)
- No traffic variation modeling
- Fixed processing times (no stochastic variation)
- Limited to 8-hour simulation windows

---

## Version History

- **v1.0.0** (2026-02-06) - Initial public release
