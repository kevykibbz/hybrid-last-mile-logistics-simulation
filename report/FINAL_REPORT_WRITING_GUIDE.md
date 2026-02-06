# Final Report Writing Guide

## Quick Reference for Academic Report

### Core Arguments to Make

#### 1. **Why Hybrid Simulation Was Necessary**
- DES excellent for order flows, queuing, and time-based events
- ABM perfect for autonomous vehicle behavior and decentralized decision-making  
- Neither technique alone could capture both dimensions
- Hybrid approach provides comprehensive system understanding

**Evidence:** Point to specific code sections where DES handles order arrivals and ABM handles vehicle autonomy.

---

#### 2. **What the Simulation Revealed**

**Major Finding #1: Capacity Crisis**
```
Normal Day:  60 orders → 12 delivered (20%)
Peak Day:   105 orders → 13 delivered (12.4%)
```
- 75% more orders = only 8% more deliveries
- System is capacity-bound, not efficiency-bound

**Major Finding #2: Systematic Delays**
- Average delivery: 4.6 hours
- Target threshold: 1.5 hours  
- 100% of deliveries missed SLA
- Not sporadic failures—fundamental design issue

**Major Finding #3: System Degradation Under Load**
- Completion rate drops 38% during peak
- Remaining 92 orders in queue (vs 48 normal)
- System approaches collapse point

---

#### 3. **Critical Evaluation Points**

**Strengths:**
✅ Clear methodology (hybrid DES+ABM)
✅ Reproducible results (seed=42)
✅ Comprehensive metrics tracking
✅ Professional code quality
✅ Multiple scenario comparison

**Limitations (be honest):**
⚠️ Simplified geography (Euclidean distance)
⚠️ No traffic variation or congestion modeling
⚠️ Fixed processing times (no variability)
⚠️ No customer time windows
⚠️ Static hub locations

**Why These Limitations Are Acceptable:**
- Focus is on methodology demonstration, not operational precision
- Simplifications make model tractable and understandable
- Core insights (capacity constraints, queuing) remain valid
- Academic exercise prioritizes technique over realism

---

### Report Section Guidelines

#### Introduction (300 words)
**Hook:** E-commerce growth creating urban logistics crisis  
**Problem:** Peak demand events (Black Friday) overwhelm last-mile delivery  
**Gap:** Need better tools to analyze capacity and performance  
**Solution:** Hybrid simulation combining DES and ABM  
**Preview:** Two scenarios reveal critical capacity constraints

#### Methodology (600 words)
**System Description:**
- 1 warehouse, 2 micro-hubs, 15 customers, 4 vehicles
- Two-tier distribution model
- 8-hour operational window

**DES Implementation:**
- SimPy environment for event scheduling
- Order arrival with exponential distribution
- Queuing at micro-hubs (SimPy Store)
- Processing time delays

**ABM Implementation:**
- Vehicles as autonomous agents
- Capacity constraints (5 orders each)
- Independent decision loops
- Dynamic location tracking

**Data Generation:**
- Synthetic network (Euclidean distances)
- 60 orders (normal), 105 orders (peak)
- Random customer assignment
- Fixed random seed for reproducibility

#### Results (500 words)
Present tables and charts from outputs/:
- results_table.csv → Table 1
- vehicle_performance_table.csv → Table 2  
- results_chart.png → Figure 1
- vehicle_performance.png → Figure 2
- network_diagram.png → Figure 3

**Narrative Structure:**
1. Normal scenario performance
2. Peak scenario performance  
3. Comparison and key differences
4. Vehicle-level analysis

#### Discussion (500 words)

**Interpret findings:**
- Capacity bottleneck explanation
- Why completion rate drops disproportionately
- Vehicle behavior analysis (balanced workload)

**Connect to theory:**
- Queuing theory: M/M/c system at saturation
- Agent coordination without central control
- System dynamics under stress

**Compare to literature:**
- Similar findings in last-mile research
- Capacity as primary constraint (cite sources)
- Micro-hub strategies (cite sources)

**Practical implications:**
- Fleet sizing recommendations (6-8 vehicles needed)
- Alternative strategies (routing optimization, hub addition)
- Peak demand management approaches

#### Critical Reflection (400 words)

**What Worked Well:**
- Hybrid methodology successfully integrated
- Clear identification of system bottlenecks
- Balanced vehicle workload emerged naturally
- Professional implementation quality

**What Could Improve:**
- More realistic geography (road networks)
- Dynamic routing algorithms
- Traffic variation modeling
- Customer time windows
- Validation against real data

**Alternative Approaches:**
- Pure optimization model (but misses dynamic behavior)
- Analytical queuing model (but oversimplifies agents)
- Spreadsheet simulation (but lacks sophistication)

**Lessons Learned:**
- Importance of capacity planning
- Value of multi-scenario analysis
- Need for both system and agent perspectives
- Trade-offs between realism and tractability

#### Conclusions (300 words)

**Summary of findings:**
- Demonstrated hybrid simulation methodology
- Identified critical capacity constraints
- Quantified peak demand impact
- Provided actionable recommendations

**Contributions:**
- Working simulation prototype
- Methodology for similar problems
- Insights for logistics operations

**Recommendations:**
- Increase fleet to 6-8 vehicles
- Implement route optimization
- Add micro-hubs or adjust locations
- Consider demand smoothing strategies

**Future Work:**
- Real-world validation
- Geographic accuracy enhancement
- Multi-objective optimization
- Extended time horizons

---

### Writing Style Tips

**Academic Tone:**
- Use third person ("the simulation demonstrates" not "we found")
- Cite sources appropriately (10-15 references minimum)
- Define technical terms on first use
- Be precise with numbers (1 decimal place for percentages)

**Clarity:**
- One main idea per paragraph
- Topic sentences at paragraph start
- Transition words between sections
- Clear figure/table captions

**Balance:**
- Acknowledge limitations honestly
- Don't oversell findings
- Be specific about scope
- Distinguish observation from interpretation

---

### Key Numbers to Reference

| Metric | Value | Use |
|--------|-------|-----|
| 20.0% | Normal completion rate | Show capacity constraint |
| 12.4% | Peak completion rate | Show system degradation |
| 4.63 hours | Average delivery time | Show SLA failure |
| 100% | Delayed orders | Emphasize systematic problem |
| +75% | Demand increase | Define peak scenario |
| -38% | Completion rate drop | Show non-linear impact |
| 4 vehicles | Fleet size | Context for recommendations |
| 242 routes | Network complexity | Show system scale |

---

### Figures and Tables Guide

**Table 1: Scenario Comparison**
- Use results_table.csv
- Caption: "Performance metrics comparison between normal and peak demand scenarios"
- Reference when discussing overall performance

**Table 2: Vehicle Performance**
- Use vehicle_performance_table.csv  
- Caption: "Orders delivered per vehicle across scenarios"
- Reference when discussing load balancing

**Figure 1: Performance Comparison Chart**
- Use results_chart.png
- Caption: "Key performance indicators under normal versus peak demand"
- Reference for visual comparison

**Figure 2: Vehicle Workload**
- Use vehicle_performance.png
- Caption: "Distribution of delivery workload across vehicle fleet"
- Reference when discussing agent behavior

**Figure 3: Network Topology**
- Use network_diagram.png
- Caption: "Simulated urban logistics network structure"
- Reference in methodology section

---

### Common Pitfalls to Avoid

❌ **Don't:** Claim the model is perfectly realistic  
✅ **Do:** Acknowledge simplifications and explain why they're acceptable

❌ **Don't:** Present results without interpretation  
✅ **Do:** Explain what the numbers mean and why they matter

❌ **Don't:** Ignore limitations  
✅ **Do:** Discuss them critically in reflection section

❌ **Don't:** Use informal language ("the simulation shows things go badly")  
✅ **Do:** Use precise academic language ("the simulation demonstrates system degradation")

❌ **Don't:** Forget to cite sources  
✅ **Do:** Support claims with academic references

❌ **Don't:** Make unsupported recommendations  
✅ **Do:** Base suggestions on simulation findings

---

### Checklist Before Submission

**Content:**
- [ ] All required sections included
- [ ] Word count ~3000 words (±10%)
- [ ] All figures/tables referenced in text
- [ ] Key findings clearly stated
- [ ] Limitations acknowledged
- [ ] Recommendations provided

**Technical:**
- [ ] Code snippets in appendix
- [ ] All visualizations included
- [ ] Tables properly formatted
- [ ] Equations (if any) properly formatted
- [ ] Citations in Harvard format

**Quality:**
- [ ] Spell-checked
- [ ] Grammar-checked  
- [ ] Consistent terminology
- [ ] Clear structure
- [ ] Professional presentation
- [ ] Numbered sections/figures/tables

**Academic Integrity:**
- [ ] All sources cited
- [ ] Own work clearly distinguished
- [ ] No plagiarism
- [ ] Proper attribution
- [ ] Declaration of originality

---

### Suggested First Paragraph

*"Urban last-mile logistics faces increasing pressure from e-commerce growth and peak demand events. During high-volume periods such as Black Friday, delivery systems must handle order volumes that can exceed normal levels by 75% or more, often with fixed fleet capacity. This study develops a hybrid simulation model combining Discrete Event Simulation (DES) and Agent-Based Modelling (ABM) to analyze system performance under normal and peak demand scenarios. The simulation models a two-tier urban distribution network with a central warehouse, two micro-hubs, and 15 customer locations, serviced by four delivery vehicles with capacity constraints. Results reveal critical capacity bottlenecks, with completion rates falling from 20% under normal conditions to 12.4% during peak demand, suggesting the need for fleet expansion or alternative operational strategies."*

---

### Harvard Reference Examples

**Journal Article:**
Savelsbergh, M. and Van Woensel, T. (2016) 'City logistics: Challenges and opportunities', *Transportation Science*, 50(2), pp. 579-590.

**Book:**
Law, A.M. (2007) *Simulation modeling and analysis*. 4th edn. New York: McGraw-Hill.

**Conference Paper:**
Borshchev, A. and Filippov, A. (2004) 'From system dynamics and discrete event to practical agent based modeling', *Proceedings of the 22nd International Conference of the System Dynamics Society*, Oxford, 25-29 July.

**Online Resource:**
SimPy (2023) *SimPy Documentation*. Available at: https://simpy.readthedocs.io/ (Accessed: 6 February 2026).

---

**Good luck with your final report!**

The simulation has provided you with solid evidence, clear findings, and plenty of material for discussion. Focus on clear explanation of your methodology, honest evaluation of results, and critical reflection on limitations. You have everything needed for a strong academic submission.
