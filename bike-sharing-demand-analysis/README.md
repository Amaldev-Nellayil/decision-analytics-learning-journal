# Bike-Sharing Demand Analysis

## Executive Summary

This assessment investigates historical Capital Bikeshare rental
activity during 2011–2012 to understand demand growth, customer
behavior, temporal patterns, and their implications for operational
planning and resource allocation.

The analysis was conducted as part of my technical learning journey
in Decision Science and Operations Research.

### Key Findings

- Average daily rentals increased by 64.43% from 2011 to 2012.
- Registered rentals grew by 67.92%, compared with 50.35% for
  casual rentals.
- Casual rentals were higher on non-working days, while registered
  rentals were higher on working days.
- Registered rentals exhibited distinct morning and evening peaks
  on working days.
- Similar hourly patterns remained visible across both years,
  despite substantial growth in rental activity.

The findings provide a foundation for investigating demand-aligned
resource allocation, bicycle redistribution, and capacity planning.

## 1. Business Problem

A bike-sharing operator wants to understand rental-demand patterns
to support decisions regarding:

- Bicycle availability.
- Operational scheduling.
- Fleet redistribution.
- Station placement and capacity.
- Future demand planning.

The objective of this assessment is to identify meaningful patterns,
develop business hypotheses, and determine what additional
information would be necessary to support operational decisions.

## 2. Dataset

The analysis uses the UCI Bike Sharing Dataset, containing
historical Capital Bikeshare rental activity in Washington, DC.

| Dataset | Observations | Granularity |
| --- | ---: | --- |
| day.csv | 731 | Daily |
| hour.csv | 17,379 | Hourly |

Observation period: January 2011 – December 2012.

[Dataset documentation and download instructions](data/README.md)

## 3. Tools and Technical Methods

- Python
- pandas
- NumPy (supporting numerical computations)
- Matplotlib
- Seaborn

Methods explored include data validation, filtering, grouped
aggregation, pivot tables, comparative analysis, percentage-growth
calculations, and exploratory visualization.

## 4. Data Understanding and Validation

The initial investigation focused on dataset structure,
granularity, missing values, duplicates, and relationships
between variables.

| Validation Check | Result |
| --- | --- |
| Duplicate daily dates | 0 |
| Duplicate hourly date-hour combinations | 0 |
| Daily rental-count consistency | Passed |
| Hourly rental-count consistency | Passed |

Total rentals were consistent with the sum of casual and
registered rentals.

An initial inspection also indicated no null values.

### Analytical Learning

Duplicate records must be defined according to the granularity
of the dataset. Repeated dates are expected in hourly data but
not in daily data.

Similarly, the absence of null values does not establish that
every expected hourly observation is present.

## 5. Demand Growth and Monthly Patterns

![Monthly rental patterns](figures/monthly_rentals.png)

### Why a Line Plot?

Monthly observations have a natural temporal ordering.
A line plot enables comparison of seasonal demand patterns
and changes between years.

### Average Daily Rental Activity

| Category | 2011 | 2012 | Growth |
| --- | ---: | ---: | ---: |
| Total | 3,405.76 | 5,599.93 | 64.43% |
| Registered | 2,728.36 | 4,581.45 | 67.92% |
| Casual | 677.40 | 1,018.48 | 50.35% |

Rental activity generally increased during warmer months
and declined toward winter.

Registered rentals accounted for most of the absolute increase
in average daily rental activity.

### Business Implication

The substantial growth in rental activity warrants investigating
whether bicycle availability, station capacity, and operational
resources kept pace with demand.

However, rental growth alone does not justify fleet expansion.
Historical fleet size, station openings, capacity utilization,
unmet demand, and investment costs would also be required.

## 6. Customer Segmentation

An initial comparison using a swarmplot examined the distribution
of daily rentals across working and non-working days.

Although the maximum observed rental count was higher on a
non-working day, a maximum value alone was insufficient to
establish typical demand behavior.

This motivated a comparison of average daily rentals, segmented
by customer category and working-day status.

![Customer segmentation](figures/customer_segmentation.png)

### Why a Heatmap?

The heatmap provides a compact comparison of grouped averages
across two categorical dimensions: customer category and day type.

### Average Daily Rentals

| Category | Non-Working Day | Working Day |
| --- | ---: | ---: |
| Casual | 1,371.13 | 606.57 |
| Registered | 2,959.03 | 3,978.25 |

### Interpretation

Casual rentals were higher on non-working days, whereas
registered rentals were higher on working days.

Non-working days include weekends and holidays.

Aggregate rental counts can therefore conceal contrasting
behavioral patterns across customer segments.

### Business Implication

Operational planning should investigate whether different
customer segments and day types require different service
availability and bicycle redistribution strategies.

## 7. Hourly Rental Patterns

![Hourly registered rentals](figures/registered_hourly_rentals.png)

### Why an Hourly Line Plot?

Comparing hourly averages preserves the time-of-day structure
of rental activity.

Separating observations by year and working-day status makes
it possible to investigate whether demand timing changed
alongside overall rental growth.

### Observations

- Registered rentals exhibited a morning peak around 8 AM
  on working days.
- A second peak appeared around 5–6 PM.
- Non-working days showed a broader midday and afternoon peak.
- The general timing of these patterns remained similar in
  both years, although rental volumes increased.

### Business Hypothesis

The working-day peaks are consistent with the hypothesis that
registered customers may use bike-sharing services for commuting.

However, aggregate rental counts cannot establish individual
travel purposes or link morning and evening rentals to the
same customer.

Customer surveys and trip-level information would be necessary
to validate this hypothesis.

### Business Implication

Investigate whether bicycle redistribution schedules and
station availability should differ between working and
non-working days.

If commuting behavior is confirmed, assess station coverage
near transit connections, employment centers, and residential
areas.

## 8. Additional Exploratory Investigation

During the original assessment, I also explored:

| Visualization | Analytical Purpose |
| --- | --- |
| Seasonal line plots | Compare seasonal and customer-category patterns |
| Swarmplot | Examine variation in daily rental activity |
| Day-of-week histogram | Explore weekday-specific rental behavior |
| Weather-category plot | Investigate weather-related differences |
| Temperature scatterplot with fitted trend | Examine associations and variability |

Rental activity was generally higher under favorable weather
conditions and positively associated with normalized temperature.

However, substantial variability remained at similar temperatures,
suggesting that temperature alone could not explain rental activity.

The overlapping day-of-week histogram was difficult to interpret
and did not establish a reliable weekday-specific conclusion.

These exploratory investigations informed the assessment but are
not reproduced by the current repository script, which generates
the three selected figures presented above.

## 9. Business Recommendations

### 9.1 Demand-Aligned Bicycle Redistribution

Evaluate different redistribution schedules for working and
non-working days.

Potential benefit:
Improved alignment between bicycle availability and periods
of historically high rental activity.

Additional information required:

- Station-level bicycle availability.
- Trip origins and destinations.
- Dock capacity.
- Redistribution costs.
- Unmet rental requests.

### 9.2 Commuter-Oriented Station Planning

Investigate registered customers' travel purposes and assess
whether station coverage serves recurring travel patterns.

Potential benefit:
Improved access and station availability for recurring users.

Additional information required:

- Customer surveys.
- Station locations.
- Trip-level records.
- Transit connections and employment centers.
- Geographic and network-capacity information.

### 9.3 Seasonal and Weather-Aware Planning

Evaluate whether fleet preparation, maintenance scheduling,
and operational planning can account for historical seasonal
and weather-related patterns.

Potential benefit:
Better operational preparation for periods of higher rental
activity.

Additional information required:

- Fleet availability.
- Maintenance constraints.
- Operating costs.
- Weather and demand forecast accuracy.

### 9.4 Operational Capacity Assessment

Investigate whether fleet size, station capacity, and
redistribution resources kept pace with observed rental growth.

Potential benefit:
Identification of potential capacity bottlenecks before
committing to additional investment.

Additional information required:

- Historical fleet and station capacity.
- Capacity utilization.
- Stockouts and unmet demand.
- Investment and operating costs.

These recommendations identify decisions worth investigating.
They do not establish that existing operations are deficient
or that the proposed changes would generate measurable savings.

## 10. Relevance to Decision Science and Operations Research

This assessment illustrates how descriptive and exploratory
analytics can provide inputs for more advanced decision models.

| Analytical Finding | Potential OR Application |
| --- | --- |
| Hourly rental patterns | Time-dependent resource allocation |
| Customer segmentation | Differentiated service planning |
| Seasonal variation | Demand forecasting and capacity planning |
| Potential commuting patterns | Facility location and network design |
| Growth in rental activity | Capacity expansion analysis |
| Differences in demand across time | Bicycle redistribution optimization |

Developing these models would require additional data,
explicit objectives, operational constraints, and appropriate
statistical or mathematical methods.

## 11. Limitations

- Recorded rental transactions are not necessarily equivalent
  to total unconstrained demand.
- Rental counts do not represent distinct customers.
- Station-level availability and origin-destination information
  are unavailable in the analyzed dataset.
- Unmet demand cannot be directly measured.
- Missing hourly observations should not automatically be
  interpreted as zero rentals.
- Observational relationships do not establish causation.
- Published charts show averages without uncertainty intervals.
- No forecasting, formal hypothesis testing, financial
  optimization, or mathematical optimization model was
  implemented.

## 12. Key Learning Outcomes

This assessment reinforced that:

- Analytical metrics must align with the business question.
- Maximum values are not necessarily representative of typical
  demand.
- Group averages enable more meaningful comparisons when
  groups contain different numbers of observations.
- Customer segmentation can reveal contrasting patterns
  hidden within aggregate data.
- Visualization is a tool for developing and evaluating
  analytical hypotheses.
- Business recommendations must account for information
  missing from the available dataset.

The most significant learning was understanding how data
preparation, numerical analysis, visualization, and business
reasoning can work together to support decision-making.

## 13. Reproducing the Analysis

1. Clone the repository.
2. Follow the dataset download instructions in data/README.md.
3. Place day.csv and hour.csv inside the data folder.
4. Install the dependencies from the repository root:

       python -m pip install -r requirements.txt

5. Execute the analysis:

       python bike-sharing-demand-analysis/bike_sharing_demand_analysis.py

The script generates three figures in the figures directory
and prints the principal validation and numerical results.
The analysis was developed and executed using Python 3.13.3.

## 14. Attribution

Fanaee-T, H. (2013). Bike Sharing [Dataset].
UCI Machine Learning Repository.

https://doi.org/10.24432/C5W894

Dataset license: CC BY 4.0.

The exploratory assessment was developed independently with
learning guidance and review feedback. The publication script
and documentation were subsequently consolidated with AI
assistance.

---

*Selected Applied Analysis | Technical Learning Review 001*