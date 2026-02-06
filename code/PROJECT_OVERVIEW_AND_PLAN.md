# Hybrid Simulation of Urban Last-Mile Logistics under Peak Demand

## 1. Assignment Overview
This project addresses the Advanced Simulation Techniques assignment for the BSc Computer Science and Digitisation programme. The objective is to design, implement, and analyse a **hybrid simulation model** of an urban last-mile logistics system during normal and peak e-commerce demand periods (e.g. Black Friday).

The study evaluates delivery performance, congestion, and resource utilisation using a combination of **Discrete Event Simulation (DES)** and **Agent-Based Modelling (ABM)**.

---

## 2. Scenario Description
The simulated logistics system consists of:
- 1 Central Warehouse
- 2 Micro-Hubs within the city
- 15 Customer Locations
- 4 Delivery Vehicles (vans or cargo bikes)

Orders flow from:
**Warehouse → Micro-Hubs → Customers**

Two demand scenarios are evaluated:
- **Scenario A:** Normal day operations
- **Scenario B:** Peak demand day (+75% order volume)

---

## 3. Simulation Techniques Used
### Discrete Event Simulation (DES)
DES is used to model:
- Order arrivals
- Queuing at facilities
- Service and processing times
- Delivery completion events

### Agent-Based Modelling (ABM)
ABM is used to model:
- Vehicles as autonomous agents
- Capacity constraints
- Route servicing behaviour
- Order assignment logic

The hybrid approach enables more realistic modelling of both **system-level flows** and **individual agent behaviour**.

---

## 4. Data Design (Synthetic)
Small, synthetic datasets are created for:
- Facilities and distances
- Order generation (timestamps, customer zones)
- Fleet configuration (vehicle count and capacity)

No real road network or real-world map data is used.

---

## 5. Key Metrics
The following metrics are recorded:
- Average delivery time per order
- Number of orders delivered per vehicle
- Percentage of delayed deliveries

---

## 6. Experiments
Two experiments are conducted:
- Scenario A: Baseline order volume
- Scenario B: Increased order volume (+75%), same fleet

Results are compared using tables and bar charts.

---

## 7. Outputs
- Python simulation prototype
- Results table
- One bar chart
- Network diagram
- Final academic report (~3000 words)

---

## 8. Tools & Technologies
- Python 3
- SimPy (Discrete Event Simulation)
- Matplotlib (visualisation)
- Pandas (data handling)

---

## 9. Expected Learning Outcomes
- Understanding hybrid simulation techniques
- Comparing modelling approaches
- Analysing system congestion and capacity limits
- Reflecting on assumptions and validation

---

## 10. Submission Artefacts
- Final report (PDF or Word)
- Appendices with code snippets
- Figures and tables
- Harvard-referenced sources
