import pandas as pd
import bar_chart_race as bcr
import matplotlib.pyplot as plt

# Load the data from the Google Sheets URL
url = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vSnzGS7nvHsNGDtKghjfAugsNKoJ0_VqxG1MWjP0h04CqYZUZIcXnCE1bXwAhOYpesMUYiR0usDHglF/pub?output=csv'
df = pd.read_csv(url)

# --- 1. DATA PREPARATION FOR BAR CHART RACE ---
# Convert the GDP column to a numeric data type first, handling any errors
df['GDP (in USD)'] = pd.to_numeric(df['GDP (in USD)'], errors='coerce')

# Pivot the data to have 'Year' as the index and countries as columns
# The fillna(0) handles any missing GDP values by setting them to zero.
gdp_pivot_df = df.pivot_table(index='Year', columns='Country Name', values='GDP (in USD)').fillna(0)

# The bar_chart_race library requires a specific data structure.
# You will use the pivoted DataFrame to generate the video.

# --- 2. GENERATING THE BAR CHART RACE ANIMATION ---
# You need to install the bar_chart_race library for this part to work.
# To install, open your terminal and run: pip install bar_chart_race
# You also need to install FFmpeg, which helps with the video conversion.

# Uncomment the following lines to run the animation code:

bcr.bar_chart_race(
    df=gdp_pivot_df,
    filename='top_10_gdp_race.mp4',
    title='Top 10 GDP Countries (1991-2022)'
)


print("The code for the bar chart race has been provided above. ")
print("Please ensure you have installed the necessary library and have FFmpeg configured.")