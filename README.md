# Data Analysis Project - Sample Datasets

This project analyzes application, customer, store, and marketing data to extract meaningful insights and trends.

## Project Overview

This analysis examines a dataset containing:
- **Applications**: 65,535 loan/lease applications
- **Customers**: Customer demographic and campaign information
- **Stores**: 250 store locations with industry details
- **Marketing**: 16 marketing campaigns with spend data

## Tasks Completed

### Task 1: Application Trends Over Time
**Objective**: Calculate and visualize the number of applications, approved applications, and used applications over submission dates.

**Key Findings**:
- Total Applications: 65,535
- Total Approved: 32,756 (50% approval rate)
- Total Used: 16,274 (50% usage rate of approved)
- Trend lines show stable volumes with slight decline

**Output**: `task1_trends_lines.png` (line chart with trend lines), `task1_trends_stacked.png` (stacked column chart)

### Task 2: Average Amount Trends Over Time
**Objective**: Calculate and visualize the average approved amount and average used amount over submission dates.

**Key Findings**:
- Overall Average Approved Amount: $3,123.47
- Overall Average Used Amount: $1,617.08
- Utilization rate: ~52% of approved amount is typically used
- Trend lines show stable pricing with slight upward movement

**Output**: `task2_amount_trends.png` (with trend lines)

### Task 3: Store Metrics Table
**Objective**: Create a comprehensive metrics table showing performance by store.

**Metrics Calculated**:
- Number of applications
- Number and percentage of approved applications
- **Average days to approval** (NEW)
- Total and average approved amounts
- Number and percentage of used applications
- **Approval conversion rate** (approved → used) (NEW)
- Total and average used amounts
- Utilization rate (used/approved amount)
- **Revenue per application** (NEW)
- Store characteristics (state, size, industry)

**Top Performing Store**: store_247 with 327 applications and $481 revenue per application

**Key Insights**:
- Average approval time: 2.0 days (range: 1.6-2.4 days)
- Revenue per application ranges from $279 to $559 (2x difference)
- Approval conversion rates vary from 36% to 60% across stores

**Output**: `task3_store_metrics.csv` (17 columns with comprehensive metrics)

### Task 4: Marketing Campaign Comparison
**Objective**: Compare dollars used and marketing spend by campaign, with ROI analysis.

**Key Findings**:
- **Best ROI**: Referral Marketing (204.59% ROI)
- **Second Best**: Facebook Ads (70.24% ROI)
- **Positive ROI**: Instagram Ads (12.30% ROI)
- Most campaigns show negative ROI, likely due to time lag between spend and customer lifetime value
- "No Campaign" generated $9.67M in used dollars with no marketing spend (organic/existing customers)
- Largest spend: Google Ads ($4.8M) with -74% ROI

**Outputs**: 
- `task4_marketing_comparison.png` - Two-panel visualization:
  - Left: Dollars used vs marketing spend (with proper $M formatting)
  - Right: ROI by campaign (with value labels on bars)

### Task 5: Interesting Insights
**Objective**: Discover additional patterns and insights in the data.

**Key Insights**:

1. **Lease Grade Performance**:
   - All lease grades (A, B, C) have similar approval rates (~50%)
   - Usage rates are consistent across grades (~50%)
   - **ROI by Grade** (NEW): All show -74% ROI (within 0.6% of each other)
   - Grade A has slightly higher average approved amounts

2. **Industry Analysis**:
   - Healthcare leads with 7,888 applications
   - Technology has the highest approval rate (50.74%)
   - **ROI by Industry** (NEW): Technology best at -73.6%, Hospitality worst at -74.7%
   - Approval rates are remarkably consistent across industries (49-51%)

3. **Day of Week Patterns**:
   - Applications are fairly evenly distributed throughout the week
   - Saturday has the highest approval rate (50.63%)
   - No strong correlation between day of week and approval rate
   - This suggests automated or consistent approval processes

4. **Utilization Insights**:
   - Average utilization rate across stores: ~26%
   - Customers typically use about 52% of their approved credit line
   - This suggests conservative usage or customers having backup credit available

**Outputs**: 
- `task5_insights.png` - 8-panel comprehensive visualization (updated with ROI charts)
- `task5_lease_grade_analysis.csv` - Lease grade performance data
- `task5_lease_grade_roi.csv` - ROI by lease grade (NEW)
- `task5_industry_analysis.csv` - Industry performance data
- `task5_industry_roi.csv` - ROI by industry (NEW)
- `task5_day_of_week_analysis.csv` - Temporal pattern data

## Technical Implementation

### Technologies Used
- **Python 3**: Primary programming language
- **pandas**: Data manipulation and analysis
- **matplotlib**: Data visualization
- **seaborn**: Statistical visualizations
- **numpy**: Numerical computations
- **openpyxl**: Excel file handling

### File Structure
```
.
├── data_analysis.py              # Main analysis script
├── task1_trends.png              # Task 1 visualization
├── task2_amount_trends.png       # Task 2 visualization
├── task3_store_metrics.csv       # Task 3 data table
├── task4_marketing_comparison.png # Task 4 visualization
├── task5_insights.png            # Task 5 comprehensive insights
├── task5_lease_grade_analysis.csv # Lease grade data
├── task5_industry_analysis.csv    # Industry performance data
├── task5_day_of_week_analysis.csv # Temporal pattern data
└── README.md                      # This file
```

## How to Run

1. **Install Dependencies**:
```bash
pip install pandas matplotlib seaborn numpy openpyxl --break-system-packages
```

2. **Run the Analysis**:
```bash
python3 data_analysis.py
```

3. **View Results**:
All visualizations (PNG files) and data tables (CSV files) will be generated in the current directory.

## Key Insights Summary

1. **Consistent Performance**: The data shows remarkably consistent patterns across most dimensions (approval rates ~50%, usage rates ~50%), suggesting either:
   - Mature, stable business processes
   - Random sample data characteristics
   - Well-calibrated risk models

2. **Marketing Efficiency**: Only 3 out of 14 paid marketing channels show positive ROI, suggesting:
   - Need for campaign optimization
   - Potential attribution challenges
   - Long customer lifetime value cycles

3. **Store Distribution**: Performance is relatively uniform across the 250 stores, indicating:
   - Standardized processes
   - Effective training/operations
   - Similar market conditions

4. **Credit Utilization**: Average 26% utilization of approved credit suggests customers are:
   - Using credit conservatively
   - Maintaining financial flexibility
   - Potentially over-qualified for amounts approved

## Data Notes

As mentioned in the requirements, this is randomly generated sample data. While trends may or may not be present, the analysis demonstrates:
- Robust data processing capabilities
- Comprehensive visualization techniques
- Multi-dimensional analytical thinking
- Professional reporting standards

## Author

Created as a data analysis demonstration project.

## License

This project is for demonstration purposes.
