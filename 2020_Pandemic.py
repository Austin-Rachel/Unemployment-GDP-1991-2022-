import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the data (if not already loaded)
url = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vSnzGS7nvHsNGDtKghjfAugsNKoJ0_VqxG1MWjP0h04CqYZUZIcXnCE1bXwAhOYpesMUYiR0usDHglF/pub?output=csv'
df = pd.read_csv(url)

# Clean the GDP column to ensure it's numeric
df['GDP (in USD)'] = pd.to_numeric(df['GDP (in USD)'], errors='coerce')

# Calculate the mean global GDP for each year
global_gdp_trend = df.groupby('Year')['GDP (in USD)'].mean().reset_index()

# Plot the global GDP trend
plt.figure(figsize=(12, 6))
sns.lineplot(data=global_gdp_trend, x='Year', y='GDP (in USD)', marker='o')
plt.title('Global Average GDP Trend (1991-2022)')
plt.xlabel('Year')
plt.ylabel('Average Global GDP (USD)')
plt.grid(True)
plt.show()