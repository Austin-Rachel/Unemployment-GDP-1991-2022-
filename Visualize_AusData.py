import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the data from the Google Sheets URL
url = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vSnzGS7nvHsNGDtKghjfAugsNKoJ0_VqxG1MWjP0h04CqYZUZIcXnCE1bXwAhOYpesMUYiR0usDHglF/pub?output=csv'
df = pd.read_csv(url)

# Print all column names to confirm they were loaded correctly
print("Column names in your DataFrame:")
print(df.columns)
print("-" * 30)


# Display the first few rows to understand the data structure
# --- 1. HISTOGRAM ---
# This plot visualizes the distribution of the Unemployment Rate.
plt.figure(figsize=(10, 6))
sns.histplot(data=df, x='Unemployment Rate', bins=20, kde=True)
plt.title('Distribution of Unemployment Rate', fontsize=16)
plt.xlabel('Unemployment Rate', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.show()


# --- 2. BAR PLOT ---
# This plot shows the number of data entries for each country.
plt.figure(figsize=(12, 7))
country_counts = df['Country Name'].value_counts()
sns.barplot(x=country_counts.index, y=country_counts.values)
plt.title('Number of Entries per Country', fontsize=16)
plt.xlabel('Country Name', fontsize=12)
plt.ylabel('Number of Entries', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()


# --- 3. BOX PLOT ---
# This plot visualizes the distribution of GDP, including outliers.
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x='GDP (in USD)')
plt.title('Distribution of GDP (with Outliers)', fontsize=16)
plt.xlabel('GDP (in USD)', fontsize=12)
plt.show()


# --- 4. SCATTER PLOT ---
# This plot shows the relationship between GDP and Unemployment Rate.
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='GDP (in USD)', y='Unemployment Rate')
plt.title('GDP vs. Unemployment Rate', fontsize=16)
plt.xlabel('GDP (in USD)', fontsize=12)
plt.ylabel('Unemployment Rate', fontsize=12)
plt.show()

# --- 5. LINE PLOT ---
# This plot shows the trend of Unemployment Rate over time for a specific country (e.g., Australia).
# plt.figure(figsize=(12, 6))


# 1. Line Charts of Global Employment Sectors
# We first need to calculate the global average for each sector for each year.
global_trends = df.groupby('Year')[[
    'Employment Sector: Agriculture',
    'Employment Sector: Industry',
    'Employment Sector: Services'
]].mean()

plt.figure(figsize=(14, 8))
plt.plot(global_trends.index, global_trends['Employment Sector: Agriculture'], label='Agriculture')
plt.plot(global_trends.index, global_trends['Employment Sector: Industry'], label='Industry')
plt.plot(global_trends.index, global_trends['Employment Sector: Services'], label='Services')

plt.title('Global Employment Sector Trends (1991-2022)', fontsize=16)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Average Employment (%)', fontsize=12)
plt.legend()
plt.grid(True)
plt.show()


# 2. Heatmaps for Unemployment and GDP
# First, pivot the data to create a matrix with countries as rows and years as columns.
# We will use the latest year's data for countries with multiple entries.
df_latest = df.sort_values('Year').drop_duplicates('Country Name', keep='last')
unemployment_pivot = df.pivot_table(index='Country Name', columns='Year', values='Unemployment Rate', aggfunc='mean')
gdp_pivot = df.pivot_table(index='Country Name', columns='Year', values='GDP (in USD)', aggfunc='mean')

# Unemployment Heatmap
plt.figure(figsize=(16, 12))
sns.heatmap(unemployment_pivot, cmap='viridis', annot=False, fmt=".1f", linewidths=.5)
plt.title('Unemployment Rate Heatmap (Countries vs. Years)', fontsize=16)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Country Name', fontsize=12)
plt.show()

# GDP Heatmap
plt.figure(figsize=(16, 12))
sns.heatmap(gdp_pivot, cmap='viridis', annot=False, fmt=".1f", linewidths=.5)
plt.title('GDP Heatmap (Countries vs. Years)', fontsize=16)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Country Name', fontsize=12)
plt.show()



# 3. Bar Charts to Highlight Top 10 GDP Countries
# a. Get top 10 countries by GDP in 1991
gdp_1991 = df[df['Year'] == 1991].sort_values('GDP (in USD)', ascending=False).head(10)

# b. Get top 10 countries by GDP in 2022
gdp_2022 = df[df['Year'] == 2022].sort_values('GDP (in USD)', ascending=False).head(10)

# Create two side-by-side bar charts
fig, axes = plt.subplots(1, 2, figsize=(20, 8))

# 1991 Bar Chart
sns.barplot(ax=axes[0], x='GDP (in USD)', y='Country Name', data=gdp_1991, palette='viridis')
axes[0].set_title('Top 10 GDP Countries in 1991', fontsize=16)
axes[0].set_xlabel('GDP (in USD)', fontsize=12)
axes[0].set_ylabel('Country Name', fontsize=12)

# 2022 Bar Chart
sns.barplot(ax=axes[1], x='GDP (in USD)', y='Country Name', data=gdp_2022, palette='viridis')
axes[1].set_title('Top 10 GDP Countries in 2022', fontsize=16)
axes[1].set_xlabel('GDP (in USD)', fontsize=12)
axes[1].set_ylabel('')  # Y-label is redundant here
plt.tight_layout()
plt.show()
# Note: Ensure that the column names used in the code match exactly with those in your DataFrame.
