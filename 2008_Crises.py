import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the data
url = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vSnzGS7nvHsNGDtKghjfAugsNKoJ0_VqxG1MWjP0h04CqYZUZIcXnCE1bXwAhOYpesMUYiR0usDHglF/pub?output=csv'
df = pd.read_csv(url)

# --- Task 1: Unemployment Spikes by Region ---
# Reuse the country-to-continent mapping
country_to_continent = {
    'Algeria': 'Africa', 'Angola': 'Africa', 'Benin': 'Africa', 'Botswana': 'Africa', 'Burkina Faso': 'Africa', 'Burundi': 'Africa', 'Cabo Verde': 'Africa', 'Cameroon': 'Africa', 'Central African Republic': 'Africa', 'Chad': 'Africa', 'Comoros': 'Africa', 'Congo, Dem. Rep.': 'Africa', 'Congo, Rep.': 'Africa', 'Cote d\'Ivoire': 'Africa', 'Djibouti': 'Africa', 'Egypt': 'Africa', 'Equatorial Guinea': 'Africa', 'Eritrea': 'Africa', 'Eswatini': 'Africa', 'Ethiopia': 'Africa', 'Gabon': 'Africa', 'Gambia': 'Africa', 'Ghana': 'Africa', 'Guinea': 'Africa', 'Guinea-Bissau': 'Africa', 'Kenya': 'Africa', 'Lesotho': 'Africa', 'Liberia': 'Africa', 'Libya': 'Africa', 'Madagascar': 'Africa', 'Malawi': 'Africa', 'Mali': 'Africa', 'Mauritania': 'Africa', 'Mauritius': 'Africa', 'Morocco': 'Africa', 'Mozambique': 'Africa', 'Namibia': 'Africa', 'Niger': 'Africa', 'Nigeria': 'Africa', 'Rwanda': 'Africa', 'Sao Tome and Principe': 'Africa', 'Senegal': 'Africa', 'Seychelles': 'Africa', 'Sierra Leone': 'Africa', 'Somalia': 'Africa', 'South Africa': 'Africa', 'South Sudan': 'Africa', 'Sudan': 'Africa', 'Tanzania': 'Africa', 'Togo': 'Africa', 'Tunisia': 'Africa', 'Uganda': 'Africa', 'Zambia': 'Africa', 'Zimbabwe': 'Africa',
    'Afghanistan': 'Asia', 'Bahrain': 'Asia', 'Bangladesh': 'Asia', 'Bhutan': 'Asia', 'Brunei Darussalam': 'Asia', 'Cambodia': 'Asia', 'China': 'Asia', 'Cyprus': 'Asia', 'Georgia': 'Asia', 'India': 'Asia', 'Indonesia': 'Asia', 'Iran, Islamic Rep.': 'Asia', 'Iraq': 'Asia', 'Israel': 'Asia', 'Japan': 'Asia', 'Jordan': 'Asia', 'Kazakhstan': 'Asia', 'Kuwait': 'Asia', 'Kyrgyz Republic': 'Asia', 'Lao PDR': 'Asia', 'Lebanon': 'Asia', 'Macao SAR, China': 'Asia', 'Malaysia': 'Asia', 'Maldives': 'Asia', 'Mongolia': 'Asia', 'Myanmar': 'Asia', 'Nepal': 'Asia', 'Oman': 'Asia', 'Pakistan': 'Asia', 'Philippines': 'Asia', 'Qatar': 'Asia', 'Russia': 'Asia', 'Saudi Arabia': 'Asia', 'Singapore': 'Asia', 'Sri Lanka': 'Asia', 'Syrian Arab Republic': 'Asia', 'Taiwan': 'Asia', 'Tajikistan': 'Asia', 'Thailand': 'Asia', 'Timor-Leste': 'Asia', 'Turkey': 'Asia', 'Turkmenistan': 'Asia', 'United Arab Emirates': 'Asia', 'Uzbekistan': 'Asia', 'Vietnam': 'Asia', 'Yemen, Rep.': 'Asia',
    'Albania': 'Europe', 'Andorra': 'Europe', 'Armenia': 'Europe', 'Austria': 'Europe', 'Azerbaijan': 'Europe', 'Belarus': 'Europe', 'Belgium': 'Europe', 'Bosnia and Herzegovina': 'Europe', 'Bulgaria': 'Europe', 'Croatia': 'Europe', 'Czech Republic': 'Europe', 'Denmark': 'Europe', 'Estonia': 'Europe', 'Finland': 'Europe', 'France': 'Europe', 'Germany': 'Europe', 'Greece': 'Europe', 'Hungary': 'Europe', 'Iceland': 'Europe', 'Ireland': 'Europe', 'Italy': 'Europe', 'Latvia': 'Europe', 'Liechtenstein': 'Europe', 'Lithuania': 'Europe', 'Luxembourg': 'Europe', 'Malta': 'Europe', 'Moldova': 'Europe', 'Monaco': 'Europe', 'Montenegro': 'Europe', 'Netherlands': 'Europe', 'North Macedonia': 'Europe', 'Norway': 'Europe', 'Poland': 'Europe', 'Portugal': 'Europe', 'Romania': 'Europe', 'San Marino': 'Europe', 'Serbia': 'Europe', 'Slovak Republic': 'Europe', 'Slovenia': 'Europe', 'Spain': 'Europe', 'Sweden': 'Europe', 'Switzerland': 'Europe', 'Ukraine': 'Europe', 'United Kingdom': 'Europe', 'Vatican City': 'Europe',
    'United States': 'North America', 'Canada': 'North America', 'Mexico': 'North America',
    'Brazil': 'South America', 'Argentina': 'South America',
    'Australia': 'Oceania', 'New Zealand': 'Oceania',
}
df['Region'] = df['Country Name'].map(country_to_continent)
df.dropna(subset=['Region'], inplace=True)

# Group data to see average unemployment by region over time
unemployment_by_region = df.groupby(['Year', 'Region'])['Unemployment Rate'].mean().reset_index()

# Plot to visualize the unemployment spike
plt.figure(figsize=(12, 6))
sns.lineplot(data=unemployment_by_region, x='Year', y='Unemployment Rate', hue='Region', marker='o')
plt.title('Unemployment Rate by Region (2005-2015)')
plt.xlabel('Year')
plt.ylabel('Average Unemployment Rate (%)')
plt.xlim(2005, 2015)
plt.grid(True)
plt.show()

# --- Task 2: GDP Recovery in Developed vs. Developing Economies ---
# Define developed and developing economies
developed_countries = ['United States', 'Japan', 'Germany', 'United Kingdom', 'France', 'Canada', 'Italy', 'Australia', 'South Korea', 'Spain']
df['Economic Status'] = df['Country Name'].apply(lambda x: 'Developed' if x in developed_countries else 'Developing')
df['GDP (in USD)'] = pd.to_numeric(df['GDP (in USD)'], errors='coerce')

# Group by economic status and year to get average GDP
gdp_by_status = df.groupby(['Year', 'Economic Status'])['GDP (in USD)'].mean().reset_index()

# Plot to compare GDP recovery
plt.figure(figsize=(12, 6))
sns.lineplot(data=gdp_by_status, x='Year', y='GDP (in USD)', hue='Economic Status', marker='o')
plt.title('Average GDP in Developed vs. Developing Economies (2005-2015)')
plt.xlabel('Year')
plt.ylabel('Average GDP (USD)')
plt.xlim(2005, 2015)
plt.grid(True)
plt.show()