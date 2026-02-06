# Contributing to Hybrid Logistics Simulation

Thank you for your interest in contributing to this project!

## Academic Context

This project was developed as part of an Advanced Simulation Techniques assignment for a BSc Computer Science and Digitisation programme. While contributions are welcome, please note that this is primarily an academic project.

## How to Contribute

### Reporting Issues
- Use the GitHub Issues tracker
- Provide clear description of the problem
- Include steps to reproduce
- Mention your Python version and OS

### Suggesting Enhancements
- Open an issue with the enhancement label
- Explain the use case and expected benefits
- Be open to discussion

### Code Contributions

#### Getting Started
1. Fork the repository
2. Create a new branch (`git checkout -b feature/improvement`)
3. Make your changes
4. Test thoroughly
5. Commit with clear messages
6. Push to your fork
7. Open a Pull Request

#### Code Style
- Follow PEP 8 Python style guidelines
- Include docstrings for functions and classes
- Comment complex logic
- Keep functions focused and modular

#### Testing
- Test all modules individually
- Run full simulation to ensure nothing breaks
- Verify outputs are generated correctly

#### Documentation
- Update README.md if needed
- Add comments to new code
- Update requirements.txt if adding dependencies

## Development Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/hybrid-logistics-simulation.git
cd hybrid-logistics-simulation

# Install dependencies
pip install -r requirements.txt

# Run tests
cd src
python data_generator.py
python metrics.py
python simulation.py
```

## Areas for Contribution

### High Priority
- Real-world map integration (OSM)
- Advanced routing algorithms
- Dynamic demand forecasting
- Additional visualization options

### Medium Priority
- More sophisticated vehicle agents
- Multi-objective optimization
- Additional scenario configurations
- Performance optimizations

### Low Priority
- UI/Web interface
- Real-time visualization
- Database integration
- API development

## Questions?

Feel free to open an issue for any questions or discussions.

## Code of Conduct

Be respectful, professional, and constructive in all interactions.
