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

# --- 1. CASE STUDIES (e.g., Nigeria vs. South Africa) ---
# Isolate the data for the two countries you want to compare
case_study_countries = ['Nigeria', 'South Africa']
case_study_df = df[df['Country Name'].isin(case_study_countries)].copy()

# --- Plotting Employment Structure Change ---
# Restructure the data to a long format suitable for plotting multiple lines
melted_df = pd.melt(case_study_df, id_vars=['Year', 'Country Name'],
                    value_vars=['Employment Sector: Agriculture',
                                'Employment Sector: Industry',
                                'Employment Sector: Services'],
                    var_name='Employment Sector',
                    value_name='Employment Percentage')

plt.figure(figsize=(12, 8))
sns.lineplot(data=melted_df, x='Year', y='Employment Percentage',
             hue='Country Name', style='Employment Sector', markers=True)

plt.title('Employment Structure Change: Nigeria vs. South Africa', fontsize=16)
plt.ylabel('Employment Percentage', fontsize=12)
plt.xlabel('Year', fontsize=12)
plt.grid(True)
plt.legend(title='Country & Sector')
plt.show()

# --- Plotting GDP change for the case studies ---
# IMPORTANT: Convert the GDP column to a numeric data type first
case_study_df['GDP (in USD)'] = pd.to_numeric(case_study_df['GDP (in USD)'], errors='coerce')

plt.figure(figsize=(10, 6))
sns.lineplot(data=case_study_df, x='Year', y='GDP (in USD)', hue='Country Name', marker='o')
plt.title('GDP Change: Nigeria vs. South Africa', fontsize=16)
plt.xlabel('Year', fontsize=12)
plt.ylabel('GDP (in USD)', fontsize=12)
plt.grid(True)
plt.show()

# --- 2. BAR CHART RACE DATA PREPARATION ---
# Pivot the data to have 'Year' as the index and countries as columns
gdp_pivot_df = df.pivot_table(index='Year', columns='Country Name', values='GDP (in USD)').fillna(0)

# Now, save this pivoted DataFrame to a CSV file.
gdp_pivot_df.to_csv('gdp_ranking_data.csv')

print("Data for bar chart race has been saved to 'gdp_ranking_data.csv'.")