"""
Data Analysis Script for Sample Datasets
Analyzes application, customer, store, and marketing data
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Load data
print("Loading data...")
customers = pd.read_excel('/mnt/user-data/uploads/sample_datasets.xlsx', sheet_name='customers')
applications = pd.read_excel('/mnt/user-data/uploads/sample_datasets.xlsx', sheet_name='applications')
stores = pd.read_excel('/mnt/user-data/uploads/sample_datasets.xlsx', sheet_name='stores')
marketing = pd.read_excel('/mnt/user-data/uploads/sample_datasets.xlsx', sheet_name='marketing')

# Data preparation
print("Preparing data...")
applications['submit_date'] = pd.to_datetime(applications['submit_date']).dt.date
applications['approved_date'] = pd.to_datetime(applications['approved_date']).dt.date
applications['used'] = applications['dollars_used'].notna()

# ============================================================================
# TASK 1: Calculate and visualize applications, approved, and used over time
# ============================================================================
print("\n=== Task 1: Application Trends Over Time ===")

# Aggregate by submission date
task1_data = applications.groupby('submit_date').agg({
    'application_id': 'count',
    'approved': 'sum',
    'used': 'sum'
}).reset_index()
task1_data.columns = ['submit_date', 'num_applications', 'num_approved', 'num_used']

print(f"Total applications: {task1_data['num_applications'].sum()}")
print(f"Total approved: {task1_data['num_approved'].sum()}")
print(f"Total used: {task1_data['num_used'].sum()}")

# Visualization - Option 1: Original Line Chart with Trend Lines
fig, ax = plt.subplots(figsize=(14, 7))

# Convert dates to numeric for trend line calculation
x_numeric = np.arange(len(task1_data))

# Plot original lines
ax.plot(task1_data['submit_date'], task1_data['num_applications'], 
        label='Applications', linewidth=2, marker='o', markersize=3, color='#3498db')
ax.plot(task1_data['submit_date'], task1_data['num_approved'], 
        label='Approved', linewidth=2, marker='s', markersize=3, color='#2ecc71')
ax.plot(task1_data['submit_date'], task1_data['num_used'], 
        label='Used', linewidth=2, marker='^', markersize=3, color='#e74c3c')

# Calculate and plot trend lines
# Applications trend
z_apps = np.polyfit(x_numeric, task1_data['num_applications'], 1)
p_apps = np.poly1d(z_apps)
trend_apps = p_apps(x_numeric)
ax.plot(task1_data['submit_date'], trend_apps, 
        linestyle='--', linewidth=2, alpha=0.7, color='#3498db', 
        label=f'Applications Trend: {trend_apps[0]:.0f} → {trend_apps[-1]:.0f}')

# Approved trend
z_approved = np.polyfit(x_numeric, task1_data['num_approved'], 1)
p_approved = np.poly1d(z_approved)
trend_approved = p_approved(x_numeric)
ax.plot(task1_data['submit_date'], trend_approved, 
        linestyle='--', linewidth=2, alpha=0.7, color='#2ecc71', 
        label=f'Approved Trend: {trend_approved[0]:.0f} → {trend_approved[-1]:.0f}')

# Used trend
z_used = np.polyfit(x_numeric, task1_data['num_used'], 1)
p_used = np.poly1d(z_used)
trend_used = p_used(x_numeric)
ax.plot(task1_data['submit_date'], trend_used, 
        linestyle='--', linewidth=2, alpha=0.7, color='#e74c3c', 
        label=f'Used Trend: {trend_used[0]:.0f} → {trend_used[-1]:.0f}')

ax.set_xlabel('Submission Date', fontsize=12)
ax.set_ylabel('Count', fontsize=12)
ax.set_title('Application Trends Over Time (with Trend Lines)', fontsize=14, fontweight='bold')
ax.legend(fontsize=10, loc='best')
ax.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('/home/claude/task1_trends_lines.png', dpi=300, bbox_inches='tight')
print("Saved: task1_trends_lines.png")
plt.close()

# Visualization - Option 2: Stacked Column Chart
fig, ax = plt.subplots(figsize=(14, 7))

# Prepare data for stacking
# We want to show: Used (bottom), Approved but not used (middle), Not approved (top)
task1_data['approved_not_used'] = task1_data['num_approved'] - task1_data['num_used']
task1_data['not_approved'] = task1_data['num_applications'] - task1_data['num_approved']

# Create stacked column chart
x_pos = range(len(task1_data))
width = 0.8

ax.bar(x_pos, task1_data['num_used'], width, 
       label='Used', color='#2ecc71', edgecolor='white', linewidth=0.5)
ax.bar(x_pos, task1_data['approved_not_used'], width, 
       bottom=task1_data['num_used'],
       label='Approved (Not Used)', color='#f39c12', edgecolor='white', linewidth=0.5)
ax.bar(x_pos, task1_data['not_approved'], width, 
       bottom=task1_data['num_used'] + task1_data['approved_not_used'],
       label='Not Approved', color='#e74c3c', edgecolor='white', linewidth=0.5)

ax.set_xlabel('Submission Date', fontsize=12)
ax.set_ylabel('Count', fontsize=12)
ax.set_title('Application Trends Over Time (Stacked Column Chart)', fontsize=14, fontweight='bold')
ax.legend(fontsize=11, loc='upper left')
ax.grid(True, alpha=0.3, axis='y')

# Set x-axis labels (show every Nth date to avoid crowding)
step = max(1, len(task1_data) // 20)  # Show ~20 labels
ax.set_xticks([i for i in range(0, len(task1_data), step)])
ax.set_xticklabels([task1_data['submit_date'].iloc[i] for i in range(0, len(task1_data), step)], 
                    rotation=45, ha='right')

plt.tight_layout()
plt.savefig('/home/claude/task1_trends_stacked.png', dpi=300, bbox_inches='tight')
print("Saved: task1_trends_stacked.png")
plt.close()

# ============================================================================
# TASK 2: Calculate and visualize average approved and used amounts over time
# ============================================================================
print("\n=== Task 2: Average Amount Trends Over Time ===")

# Calculate averages by submission date
task2_data = applications[applications['approved']].groupby('submit_date').agg({
    'approved_amount': 'mean',
    'dollars_used': 'mean'
}).reset_index()
task2_data.columns = ['submit_date', 'avg_approved_amount', 'avg_used_amount']

print(f"Overall average approved amount: ${task2_data['avg_approved_amount'].mean():.2f}")
print(f"Overall average used amount: ${task2_data['avg_used_amount'].mean():.2f}")

# Visualization
fig, ax = plt.subplots(figsize=(14, 7))

# Convert dates to numeric for trend line calculation
x_numeric = np.arange(len(task2_data))

# Plot original lines
ax.plot(task2_data['submit_date'], task2_data['avg_approved_amount'], 
        label='Avg Approved Amount', linewidth=2, marker='o', markersize=3, color='green')
ax.plot(task2_data['submit_date'], task2_data['avg_used_amount'], 
        label='Avg Used Amount', linewidth=2, marker='s', markersize=3, color='orange')

# Calculate and plot trend lines
# Approved amount trend
z_approved = np.polyfit(x_numeric, task2_data['avg_approved_amount'], 1)
p_approved = np.poly1d(z_approved)
trend_approved = p_approved(x_numeric)
ax.plot(task2_data['submit_date'], trend_approved, 
        linestyle='--', linewidth=2, alpha=0.7, color='green', 
        label=f'Approved Amount Trend: ${trend_approved[0]:.0f} → ${trend_approved[-1]:.0f}')

# Used amount trend
z_used = np.polyfit(x_numeric, task2_data['avg_used_amount'], 1)
p_used = np.poly1d(z_used)
trend_used = p_used(x_numeric)
ax.plot(task2_data['submit_date'], trend_used, 
        linestyle='--', linewidth=2, alpha=0.7, color='orange', 
        label=f'Used Amount Trend: ${trend_used[0]:.0f} → ${trend_used[-1]:.0f}')

ax.set_xlabel('Submission Date', fontsize=12)
ax.set_ylabel('Amount ($)', fontsize=12)
ax.set_title('Average Approved and Used Amounts Over Time (with Trend Lines)', fontsize=14, fontweight='bold')
ax.legend(fontsize=10)
ax.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('/home/claude/task2_amount_trends.png', dpi=300, bbox_inches='tight')
print("Saved: task2_amount_trends.png")
plt.close()

# ============================================================================
# TASK 3: Create metrics table by store
# ============================================================================
print("\n=== Task 3: Metrics by Store ===")

# Calculate metrics by store
store_metrics = applications.groupby('store').agg({
    'application_id': 'count',
    'approved': 'sum',
    'approved_amount': 'sum',
    'used': 'sum',
    'dollars_used': 'sum'
}).reset_index()

store_metrics.columns = ['store', 'num_applications', 'num_approved', 
                         'total_approved_amount', 'num_used', 'total_used_amount']

# Calculate percentages and averages
store_metrics['approval_rate'] = (store_metrics['num_approved'] / 
                                   store_metrics['num_applications'] * 100).round(2)
store_metrics['usage_rate'] = (store_metrics['num_used'] / 
                               store_metrics['num_approved'] * 100).round(2)
store_metrics['avg_approved_amount'] = (store_metrics['total_approved_amount'] / 
                                        store_metrics['num_approved']).round(2)
store_metrics['avg_used_amount'] = (store_metrics['total_used_amount'] / 
                                    store_metrics['num_used']).round(2)
store_metrics['utilization_rate'] = (store_metrics['total_used_amount'] / 
                                     store_metrics['total_approved_amount'] * 100).round(2)

# NEW METRICS
# 1. Average time from submission to approval (in days)
approved_apps = applications[applications['approved']].copy()
approved_apps['days_to_approval'] = (pd.to_datetime(approved_apps['approved_date']) - 
                                     pd.to_datetime(approved_apps['submit_date'])).dt.days
avg_days_to_approval = approved_apps.groupby('store')['days_to_approval'].mean().reset_index()
avg_days_to_approval.columns = ['store', 'avg_days_to_approval']
store_metrics = store_metrics.merge(avg_days_to_approval, on='store', how='left')
store_metrics['avg_days_to_approval'] = store_metrics['avg_days_to_approval'].round(2)

# 2. Approval conversion rate (approved that were used / approved)
store_metrics['approval_conversion_rate'] = (store_metrics['num_used'] / 
                                             store_metrics['num_approved'] * 100).round(2)

# 3. Revenue per application (total used amount / num applications)
store_metrics['revenue_per_application'] = (store_metrics['total_used_amount'] / 
                                            store_metrics['num_applications']).round(2)

# Merge with store information
store_metrics = store_metrics.merge(stores[['store', 'state', 'size', 'industry']], 
                                    on='store', how='left')

# Reorder columns for better readability
store_metrics = store_metrics[[
    'store', 'state', 'size', 'industry',
    'num_applications', 'num_approved', 'approval_rate',
    'avg_days_to_approval',
    'num_used', 'usage_rate', 'approval_conversion_rate',
    'total_approved_amount', 'avg_approved_amount',
    'total_used_amount', 'avg_used_amount', 'utilization_rate',
    'revenue_per_application'
]]

# Sort by number of applications
store_metrics = store_metrics.sort_values('num_applications', ascending=False)

# Save to CSV
store_metrics.to_csv('/home/claude/task3_store_metrics.csv', index=False)
print(f"Created metrics table with {len(store_metrics)} stores")
print("\nTop 10 stores by number of applications:")
print(store_metrics.head(10)[['store', 'num_applications', 'approval_rate', 
                               'avg_days_to_approval', 'approval_conversion_rate',
                               'revenue_per_application']])
print("\nSaved: task3_store_metrics.csv")

# ============================================================================
# TASK 4: Compare used dollars and spend amount by Marketing name
# ============================================================================
print("\n=== Task 4: Marketing Campaign Analysis ===")

# Merge applications with customers to get campaign info
app_customers = applications.merge(customers[['customer_id', 'campaign']], 
                                   on='customer_id', how='left')

# Merge with marketing to get campaign names and spend
app_marketing = app_customers.merge(marketing[['id', 'name', 'spend']], 
                                    left_on='campaign', right_on='id', how='left')

# Calculate total dollars used by marketing campaign
marketing_analysis = app_marketing.groupby('name').agg({
    'dollars_used': 'sum',
    'spend': 'first',
    'application_id': 'count'
}).reset_index()
marketing_analysis.columns = ['marketing_name', 'total_dollars_used', 
                              'marketing_spend', 'num_applications']

# Fill NaN with 0 for used dollars
marketing_analysis['total_dollars_used'] = marketing_analysis['total_dollars_used'].fillna(0)

# Calculate ROI
marketing_analysis['roi'] = ((marketing_analysis['total_dollars_used'] - 
                             marketing_analysis['marketing_spend']) / 
                            marketing_analysis['marketing_spend'] * 100).round(2)

# Sort by marketing spend
marketing_analysis = marketing_analysis.sort_values('marketing_spend', ascending=False)

print("\nMarketing Campaign Performance:")
print(marketing_analysis)

# Visualization
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))

# Plot 1: Bar chart comparison
x_pos = np.arange(len(marketing_analysis))
width = 0.35

bars1 = ax1.bar(x_pos - width/2, marketing_analysis['total_dollars_used'], 
                width, label='Dollars Used', color='#2ecc71')
bars2 = ax1.bar(x_pos + width/2, marketing_analysis['marketing_spend'], 
                width, label='Marketing Spend', color='#e74c3c')

ax1.set_xlabel('Marketing Campaign', fontsize=12)
ax1.set_ylabel('Amount ($)', fontsize=12)
ax1.set_title('Dollars Used vs Marketing Spend by Campaign', fontsize=14, fontweight='bold')
ax1.set_xticks(x_pos)
ax1.set_xticklabels(marketing_analysis['marketing_name'], rotation=45, ha='right')
ax1.legend(fontsize=11)
ax1.grid(True, alpha=0.3, axis='y')

# Format y-axis to show millions with dollar sign
ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))

# Plot 2: ROI by campaign
colors = ['#2ecc71' if roi > 0 else '#e74c3c' for roi in marketing_analysis['roi']]
bars = ax2.barh(marketing_analysis['marketing_name'], marketing_analysis['roi'], color=colors)
ax2.set_xlabel('ROI (%)', fontsize=12)
ax2.set_ylabel('Marketing Campaign', fontsize=12)
ax2.set_title('Return on Investment by Campaign', fontsize=14, fontweight='bold')
ax2.axvline(x=0, color='black', linestyle='-', linewidth=0.8)
ax2.grid(True, alpha=0.3, axis='x')

# Add value labels to bars
for i, (bar, roi) in enumerate(zip(bars, marketing_analysis['roi'])):
    # Skip infinite values (No Campaign)
    if np.isinf(roi):
        label = 'N/A'
        x_pos = 0
    else:
        label = f'{roi:.1f}%'
        x_pos = roi
    
    # Position label at end of bar with some padding
    if roi > 0:
        ax2.text(x_pos + 5, bar.get_y() + bar.get_height()/2, label,
                va='center', ha='left', fontsize=9, fontweight='bold')
    else:
        ax2.text(x_pos - 5, bar.get_y() + bar.get_height()/2, label,
                va='center', ha='right', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig('/home/claude/task4_marketing_comparison.png', dpi=300, bbox_inches='tight')
print("\nSaved: task4_marketing_comparison.png")
plt.close()

# ============================================================================
# TASK 5: Interesting insights from the data
# ============================================================================
print("\n=== Task 5: Interesting Insights ===")

# Insight 1: Lease grade analysis
print("\n1. Lease Grade Performance:")
grade_analysis = applications[applications['approved']].groupby('lease_grade').agg({
    'application_id': 'count',
    'approved_amount': 'mean',
    'dollars_used': lambda x: x.notna().sum(),
    'approved': 'count'
}).reset_index()
grade_analysis.columns = ['lease_grade', 'num_applications', 'avg_approved_amount', 
                          'num_used', 'total_approved']
grade_analysis['usage_rate'] = (grade_analysis['num_used'] / 
                                grade_analysis['total_approved'] * 100).round(2)
grade_analysis = grade_analysis.sort_values('lease_grade')
print(grade_analysis)

# NEW: ROI by Lease Grade
grade_roi = applications[applications['approved']].groupby('lease_grade').agg({
    'approved_amount': 'sum',
    'dollars_used': 'sum'
}).reset_index()
grade_roi['roi'] = ((grade_roi['dollars_used'] - grade_roi['approved_amount']) / 
                    grade_roi['approved_amount'] * 100).round(2)
grade_roi = grade_roi.sort_values('lease_grade')
print("\nROI by Lease Grade:")
print(grade_roi[['lease_grade', 'approved_amount', 'dollars_used', 'roi']])

# Insight 2: Industry performance
print("\n2. Industry Performance:")
app_stores = applications.merge(stores[['store', 'industry']], on='store', how='left')
industry_analysis = app_stores.groupby('industry').agg({
    'application_id': 'count',
    'approved': 'sum',
    'approved_amount': 'mean',
    'dollars_used': 'sum'
}).reset_index()
industry_analysis.columns = ['industry', 'num_applications', 'num_approved', 
                             'avg_approved_amount', 'total_used']
industry_analysis['approval_rate'] = (industry_analysis['num_approved'] / 
                                      industry_analysis['num_applications'] * 100).round(2)
industry_analysis = industry_analysis.sort_values('num_applications', ascending=False)
print(industry_analysis.head(10))

# NEW: ROI by Industry
industry_roi = app_stores[app_stores['approved']].groupby('industry').agg({
    'approved_amount': 'sum',
    'dollars_used': 'sum'
}).reset_index()
industry_roi['roi'] = ((industry_roi['dollars_used'] - industry_roi['approved_amount']) / 
                       industry_roi['approved_amount'] * 100).round(2)
industry_roi = industry_roi.sort_values('roi', ascending=False)
print("\nROI by Industry:")
print(industry_roi)

# Insight 3: Temporal patterns
print("\n3. Day of Week Analysis:")
applications['day_of_week'] = pd.to_datetime(applications['submit_date']).dt.day_name()
dow_analysis = applications.groupby('day_of_week').agg({
    'application_id': 'count',
    'approved': lambda x: (x.sum() / len(x) * 100)
}).reset_index()
dow_analysis.columns = ['day_of_week', 'num_applications', 'approval_rate']
# Order by day of week
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
dow_analysis['day_of_week'] = pd.Categorical(dow_analysis['day_of_week'], 
                                              categories=day_order, ordered=True)
dow_analysis = dow_analysis.sort_values('day_of_week')
print(dow_analysis)

# Create comprehensive visualization for insights
fig = plt.figure(figsize=(18, 16))
gs = fig.add_gridspec(4, 2, hspace=0.3, wspace=0.3)

# Plot 1: Lease Grade Usage Rate
ax1 = fig.add_subplot(gs[0, 0])
ax1.bar(grade_analysis['lease_grade'], grade_analysis['usage_rate'], 
        color='steelblue', edgecolor='black')
ax1.set_xlabel('Lease Grade', fontsize=11)
ax1.set_ylabel('Usage Rate (%)', fontsize=11)
ax1.set_title('Usage Rate by Lease Grade', fontsize=12, fontweight='bold')
ax1.grid(True, alpha=0.3, axis='y')

# Plot 2: ROI by Lease Grade (NEW)
ax2 = fig.add_subplot(gs[0, 1])
colors_grade = ['#2ecc71' if roi > 0 else '#e74c3c' for roi in grade_roi['roi']]
bars_grade = ax2.bar(grade_roi['lease_grade'], grade_roi['roi'], 
                     color=colors_grade, edgecolor='black')
ax2.set_xlabel('Lease Grade', fontsize=11)
ax2.set_ylabel('ROI (%)', fontsize=11)
ax2.set_title('ROI by Lease Grade', fontsize=12, fontweight='bold')
ax2.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
ax2.grid(True, alpha=0.3, axis='y')
# Add value labels
for bar, roi in zip(bars_grade, grade_roi['roi']):
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height,
            f'{roi:.1f}%', ha='center', va='bottom' if roi > 0 else 'top', fontsize=10, fontweight='bold')

# Plot 3: Industry Approval Rate
ax3 = fig.add_subplot(gs[1, 0])
top_industries = industry_analysis.head(10).sort_values('approval_rate', ascending=True)
ax3.barh(top_industries['industry'], top_industries['approval_rate'], 
         color='coral', edgecolor='black')
ax3.set_xlabel('Approval Rate (%)', fontsize=11)
ax3.set_ylabel('Industry', fontsize=11)
ax3.set_title('Top 10 Industries by Approval Rate', fontsize=12, fontweight='bold')
ax3.grid(True, alpha=0.3, axis='x')

# Plot 4: ROI by Industry (NEW)
ax4 = fig.add_subplot(gs[1, 1])
top_roi_industries = industry_roi.head(10).sort_values('roi', ascending=True)
colors_ind = ['#2ecc71' if roi > 0 else '#e74c3c' for roi in top_roi_industries['roi']]
bars_ind = ax4.barh(top_roi_industries['industry'], top_roi_industries['roi'], 
                    color=colors_ind, edgecolor='black')
ax4.set_xlabel('ROI (%)', fontsize=11)
ax4.set_ylabel('Industry', fontsize=11)
ax4.set_title('Top 10 Industries by ROI', fontsize=12, fontweight='bold')
ax4.axvline(x=0, color='black', linestyle='-', linewidth=0.8)
ax4.grid(True, alpha=0.3, axis='x')
# Add value labels
for bar, roi in zip(bars_ind, top_roi_industries['roi']):
    width = bar.get_width()
    ax4.text(width + (1 if roi > 0 else -1), bar.get_y() + bar.get_height()/2,
            f'{roi:.1f}%', ha='left' if roi > 0 else 'right', va='center', fontsize=9, fontweight='bold')

# Plot 5: Day of Week Pattern
ax5 = fig.add_subplot(gs[2, 0])
ax5.bar(dow_analysis['day_of_week'], dow_analysis['num_applications'], 
        color='lightgreen', edgecolor='black')
ax5.set_xlabel('Day of Week', fontsize=11)
ax5.set_ylabel('Number of Applications', fontsize=11)
ax5.set_title('Applications by Day of Week', fontsize=12, fontweight='bold')
ax5.tick_params(axis='x', rotation=45)
ax5.grid(True, alpha=0.3, axis='y')

# Plot 6: Approval Rate by Day of Week
ax6 = fig.add_subplot(gs[2, 1])
ax6.plot(dow_analysis['day_of_week'], dow_analysis['approval_rate'], 
         marker='o', linewidth=2, markersize=8, color='purple')
ax6.set_xlabel('Day of Week', fontsize=11)
ax6.set_ylabel('Approval Rate (%)', fontsize=11)
ax6.set_title('Approval Rate by Day of Week', fontsize=12, fontweight='bold')
ax6.tick_params(axis='x', rotation=45)
ax6.grid(True, alpha=0.3)

# Plot 7: Average Approved Amount by Lease Grade
ax7 = fig.add_subplot(gs[3, 0])
ax7.bar(grade_analysis['lease_grade'], grade_analysis['avg_approved_amount'], 
        color='gold', edgecolor='black')
ax7.set_xlabel('Lease Grade', fontsize=11)
ax7.set_ylabel('Average Approved Amount ($)', fontsize=11)
ax7.set_title('Average Approved Amount by Lease Grade', fontsize=12, fontweight='bold')
ax7.grid(True, alpha=0.3, axis='y')

# Plot 8: Top Industries by Total Used Amount
ax8 = fig.add_subplot(gs[3, 1])
top_used = industry_analysis.nlargest(10, 'total_used').sort_values('total_used', ascending=True)
ax8.barh(top_used['industry'], top_used['total_used'], 
         color='teal', edgecolor='black')
ax8.set_xlabel('Total Used Amount ($)', fontsize=11)
ax8.set_ylabel('Industry', fontsize=11)
ax8.set_title('Top 10 Industries by Total Used Amount', fontsize=12, fontweight='bold')
ax8.grid(True, alpha=0.3, axis='x')
# Format x-axis
ax8.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))

plt.savefig('/home/claude/task5_insights.png', dpi=300, bbox_inches='tight')
print("\nSaved: task5_insights.png")
plt.close()

# Save additional data
grade_analysis.to_csv('/home/claude/task5_lease_grade_analysis.csv', index=False)
grade_roi.to_csv('/home/claude/task5_lease_grade_roi.csv', index=False)
industry_analysis.to_csv('/home/claude/task5_industry_analysis.csv', index=False)
industry_roi.to_csv('/home/claude/task5_industry_roi.csv', index=False)
dow_analysis.to_csv('/home/claude/task5_day_of_week_analysis.csv', index=False)

print("\n" + "="*80)
print("ANALYSIS COMPLETE!")
print("="*80)
print("\nGenerated files:")
print("- task1_trends.png: Application trends over time")
print("- task2_amount_trends.png: Average amount trends over time")
print("- task3_store_metrics.csv: Comprehensive store metrics table")
print("- task4_marketing_comparison.png: Marketing campaign comparison")
print("- task5_insights.png: Interesting insights visualization")
print("- task5_lease_grade_analysis.csv: Lease grade performance data")
print("- task5_industry_analysis.csv: Industry performance data")
print("- task5_day_of_week_analysis.csv: Day of week patterns data")
