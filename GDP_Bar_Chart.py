import pandas as pd

# Load the data from the Google Sheets URL and assign it to the variable 'df'
url = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vSnzGS7nvHsNGDtKghjfAugsNKoJ0_VqxG1MWjP0h04CqYZUZIcXnCE1bXwAhOYpesMUYiR0usDHglF/pub?output=csv'
df = pd.read_csv(url)

# This is the code you had, which will now work because 'df' is defined
gdp_pivot_df = df.pivot_table(index='Year', columns='Country Name', values='GDP (in USD)').fillna(0)
gdp_pivot_df.to_csv('gdp_ranking_data.csv')

# After saving the CSV, you can use the bar_chart_race library to generate the video:
# import bar_chart_race as bcr
# bcr.bar_chart_race(df=gdp_pivot_df, title='Top 10 GDP Countries (1991-2022)')