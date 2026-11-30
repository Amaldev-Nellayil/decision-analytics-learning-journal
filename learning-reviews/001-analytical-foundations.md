# Technical Learning Review 001

## Building Foundations for Decision Science and Operations Research

**Learning period:** November 15–29, 2026

## 1. Learning Objective

Develop computational, statistical, and mathematical
capabilities for quantitative business problem-solving,
Decision Science, and Operations Research.

The objective is to understand how analytical tools can
support business decisions rather than learn individual
Python libraries in isolation.

## 2. Technical Learning Summary

| Tool | Concepts Practiced | Analytical Application |
| --- | --- | --- |
| Python | Functions, loops, conditionals, indexing | Computational problem-solving |
| NumPy | Arrays, broadcasting, vectorization, simulation | Numerical modeling |
| pandas | Filtering, aggregation, joins, pivot tables | Data preparation and business metrics |
| Matplotlib | Plotting and chart customization | Analytical communication |
| Seaborn | Line plots, heatmaps, swarmplots, histograms | Exploratory data analysis |
| SciPy.stats | Probability distributions, CDF, PPF, Box-Cox transformation | Uncertainty analysis |
| Statsmodels | Introductory exploration | Statistical modeling |
| Gurobi | Introductory exploration | Mathematical optimization |

## 3. Numerical Modeling and Business Decisions

### Pricing and Capacity Allocation

Explored a synthetic four-product business scenario involving
alternative pricing strategies and a shared fulfillment
capacity of 500 units.

| Parameter | Strategy A | Strategy B |
| --- | --- | --- |
| Price change | +8% | -4% |
| Expected demand change | -7% | +18% |

Applied numerical calculations, vectorization, contribution
analysis, and greedy capacity allocation.

Key learning: Higher demand and capacity utilization do not
necessarily produce greater profitability.

OR relevance: Product-mix optimization, resource allocation,
objective functions, and capacity constraints.

### Service Operations and Workload Analysis

Investigated synthetic service operations data involving
case arrivals, processing volumes, backlog, and handling
workload.

Explored how resource requirements can differ when workload
is measured using processing time instead of transaction
volume alone.

A negative backlog value also highlighted the importance
of checking operational feasibility and model assumptions.

OR relevance: Workforce planning, service capacity,
and operational modeling.

## 4. Data Preparation and Business Analytics

Applied pandas to practice exercises involving:

- Product profitability and contribution margins.
- Regional performance comparisons.
- Investment scenario analysis.
- Missing values and duplicate records.
- Service-level performance metrics.
- Data integration and grouped reporting.

Additional practice included Kaggle Learn exercises.

### Analytical Lessons

- The appropriate unit of analysis depends on the decision.
- Aggregate margins are not necessarily the arithmetic
  average of individual product margins.
- Missing values require investigation of their business
  meaning.
- Data transformations can affect metric interpretation.
- KPI calculations require appropriate denominators.

Reliable analytical inputs are essential before developing
statistical or mathematical optimization models.

## 5. Exploratory Analysis of Real-World Demand

### Bike-Sharing Demand Analysis

Investigated historical Capital Bikeshare rental activity
using the UCI Bike Sharing Dataset for 2011–2012.

The assessment included:

- 731 daily observations.
- 17,379 hourly observations.
- Temporal and seasonal rental patterns.
- Customer segmentation.
- Working-day and non-working-day comparisons.
- Weather-related exploratory analysis.

### Key Findings

| Category | Growth in Average Daily Rentals |
| --- | ---: |
| Total | 64.43% |
| Registered | 67.92% |
| Casual | 50.35% |

Registered and casual rentals exhibited contrasting
patterns across working and non-working days.

![Hourly rental patterns](../bike-sharing-demand-analysis/figures/registered_hourly_rentals.png)

Registered rentals exhibited distinct morning and evening
peaks on working days, consistent with a potential
commuting-use hypothesis.

However, additional trip-level and station-level data
would be necessary to validate the hypothesis and inform
specific operational decisions.

### Decision Implications

- Investigate demand-aligned bicycle redistribution.
- Evaluate station placement and capacity.
- Assess whether capacity kept pace with rental growth.
- Investigate seasonal and weather-aware planning.

These are proposals for further investigation, not
validated optimization results.

[View the complete analytical assessment](../bike-sharing-demand-analysis/README.md)

## 6. Probability and Uncertainty

Explored probabilistic capacity planning using NumPy and
SciPy through a synthetic daily demand simulation.

### Model Assumptions

| Parameter | Value |
| --- | ---: |
| Assumed mean daily demand | 500 units |
| Assumed standard deviation | 100 units |
| Simulated observations | 10,000 |

### Recorded Exercise Results

| Measure | Result |
| --- | ---: |
| Estimated probability of exceeding 650 units | 6.60% |
| Approximate capacity for 90% day-level demand coverage | 628 units |
| Simulated average shortage at capacity 628 | 4.5731 units/day |

These are recorded results from the original learning
exercise. Its source implementation is not currently
included in this repository.

### Analytical Lessons

- Average demand alone is insufficient for capacity planning.
- Shortage probability and shortage magnitude are different.
- Day-level demand coverage differs from unit fill rate.
- Financial information is required to evaluate whether
  additional capacity is economically justified.

OR relevance: Monte Carlo simulation, probabilistic capacity
planning, service-level design, and decision-making under
uncertainty.

## 7. Connecting the Analytical Toolkit

| Analytical Stage | Supporting Tools |
| --- | --- |
| Data preparation and validation | Python, pandas, SQL |
| Numerical modeling | NumPy, pandas |
| Exploratory analysis | Matplotlib, Seaborn |
| Probability and uncertainty | SciPy, NumPy |
| Statistical inference and prediction | Further development |
| Mathematical optimization | Gurobi - developing |

The long-term objective is to integrate these capabilities
into a complete quantitative decision-support workflow.

## 8. Next Learning Milestone

### Workforce Optimization Under Demand Uncertainty

The next applied project will investigate workforce
requirements and shift allocation using historical
banking call-center data.

Planned areas of development:

- Demand characterization and variability.
- Probability distributions and statistical analysis.
- Workload-based staffing requirements.
- Linear and integer programming.
- Mathematical optimization using Gurobi.
- Cost and capacity trade-offs.

The objective is to connect observed demand, uncertainty,
and operational constraints to workforce allocation decisions.

## 9. Scope and Limitations

This review documents an ongoing learning journey involving
independent analysis, guided exercises, and synthetic
business scenarios.

Recorded exercise results do not represent implemented
business improvements.

Some earlier exercise implementations are not included
in this repository.

Advanced statistical inference, predictive modeling,
and validated solver-based optimization remain areas
of further development.

AI assistance was used for learning guidance, feedback,
and consolidation of publication materials.

## 10. Learning Resources

- [Harvard CS50P](https://cs50.harvard.edu/python/)
- [NumPy](https://numpy.org/doc/)
- [pandas](https://pandas.pydata.org/docs/)
- [Matplotlib](https://matplotlib.org/stable/)
- [Seaborn](https://seaborn.pydata.org/)
- [SciPy Statistics](https://docs.scipy.org/doc/scipy/reference/stats.html)
- [Kaggle Learn](https://www.kaggle.com/learn)
- [UCI Bike Sharing Dataset](https://archive.ics.uci.edu/dataset/275/bike-sharing-dataset)

---

*Technical Learning Review 001 | November 2026*