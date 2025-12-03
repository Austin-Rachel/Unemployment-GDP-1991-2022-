import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Load the data
url = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vSnzGS7nvHsNGDtKghjfAugsNKoJ0_VqxG1MWjP0h04CqYZUZIcXnCE1bXwAhOYpesMUYiR0usDHglF/pub?output=csv'
df = pd.read_csv(url)

# Create a dictionary to map countries to continents
country_to_continent = {
    'Algeria': 'Africa', 'Angola': 'Africa', 'Benin': 'Africa', 'Botswana': 'Africa', 'Burkina Faso': 'Africa', 'Burundi': 'Africa', 'Cabo Verde': 'Africa', 'Cameroon': 'Africa', 'Central African Republic': 'Africa', 'Chad': 'Africa', 'Comoros': 'Africa', 'Congo, Dem. Rep.': 'Africa', 'Congo, Rep.': 'Africa', 'Cote d\'Ivoire': 'Africa', 'Djibouti': 'Africa', 'Egypt': 'Africa', 'Equatorial Guinea': 'Africa', 'Eritrea': 'Africa', 'Eswatini': 'Africa', 'Ethiopia': 'Africa', 'Gabon': 'Africa', 'Gambia': 'Africa', 'Ghana': 'Africa', 'Guinea': 'Africa', 'Guinea-Bissau': 'Africa', 'Kenya': 'Africa', 'Lesotho': 'Africa', 'Liberia': 'Africa', 'Libya': 'Africa', 'Madagascar': 'Africa', 'Malawi': 'Africa', 'Mali': 'Africa', 'Mauritania': 'Africa', 'Mauritius': 'Africa', 'Morocco': 'Africa', 'Mozambique': 'Africa', 'Namibia': 'Africa', 'Niger': 'Africa', 'Nigeria': 'Africa', 'Rwanda': 'Africa', 'Sao Tome and Principe': 'Africa', 'Senegal': 'Africa', 'Seychelles': 'Africa', 'Sierra Leone': 'Africa', 'Somalia': 'Africa', 'South Africa': 'Africa', 'South Sudan': 'Africa', 'Sudan': 'Africa', 'Tanzania': 'Africa', 'Togo': 'Africa', 'Tunisia': 'Africa', 'Uganda': 'Africa', 'Zambia': 'Africa', 'Zimbabwe': 'Africa',
    'Afghanistan': 'Asia', 'Bahrain': 'Asia', 'Bangladesh': 'Asia', 'Bhutan': 'Asia', 'Brunei Darussalam': 'Asia', 'Cambodia': 'Asia', 'China': 'Asia', 'Cyprus': 'Asia', 'Georgia': 'Asia', 'India': 'Asia', 'Indonesia': 'Asia', 'Iran, Islamic Rep.': 'Asia', 'Iraq': 'Asia', 'Israel': 'Asia', 'Japan': 'Asia', 'Jordan': 'Asia', 'Kazakhstan': 'Asia', 'Kuwait': 'Asia', 'Kyrgyz Republic': 'Asia', 'Lao PDR': 'Asia', 'Lebanon': 'Asia', 'Macao SAR, China': 'Asia', 'Malaysia': 'Asia', 'Maldives': 'Asia', 'Mongolia': 'Asia', 'Myanmar': 'Asia', 'Nepal': 'Asia', 'Oman': 'Asia', 'Pakistan': 'Asia', 'Philippines': 'Asia', 'Qatar': 'Asia', 'Russia': 'Asia', 'Saudi Arabia': 'Asia', 'Singapore': 'Asia', 'Sri Lanka': 'Asia', 'Syrian Arab Republic': 'Asia', 'Taiwan': 'Asia', 'Tajikistan': 'Asia', 'Thailand': 'Asia', 'Timor-Leste': 'Asia', 'Turkey': 'Asia', 'Turkmenistan': 'Asia', 'United Arab Emirates': 'Asia', 'Uzbekistan': 'Asia', 'Vietnam': 'Asia', 'Yemen, Rep.': 'Asia',
    'Albania': 'Europe', 'Andorra': 'Europe', 'Armenia': 'Europe', 'Austria': 'Europe', 'Azerbaijan': 'Europe', 'Belarus': 'Europe', 'Belgium': 'Europe', 'Bosnia and Herzegovina': 'Europe', 'Bulgaria': 'Europe', 'Croatia': 'Europe', 'Czech Republic': 'Europe', 'Denmark': 'Europe', 'Estonia': 'Europe', 'Finland': 'Europe', 'France': 'Europe', 'Germany': 'Europe', 'Greece': 'Europe', 'Hungary': 'Europe', 'Iceland': 'Europe', 'Ireland': 'Europe', 'Italy': 'Europe', 'Latvia': 'Europe', 'Liechtenstein': 'Europe', 'Lithuania': 'Europe', 'Luxembourg': 'Europe', 'Malta': 'Europe', 'Moldova': 'Europe', 'Monaco': 'Europe', 'Montenegro': 'Europe', 'Netherlands': 'Europe', 'North Macedonia': 'Europe', 'Norway': 'Europe', 'Poland': 'Europe', 'Portugal': 'Europe', 'Romania': 'Europe', 'San Marino': 'Europe', 'Serbia': 'Europe', 'Slovak Republic': 'Europe', 'Slovenia': 'Europe', 'Spain': 'Europe', 'Sweden': 'Europe', 'Switzerland': 'Europe', 'Ukraine': 'Europe', 'United Kingdom': 'Europe', 'Vatican City': 'Europe',
    'United States': 'North America', 'Canada': 'North America', 'Mexico': 'North America',
    'Brazil': 'South America', 'Argentina': 'South America',
    'Australia': 'Oceania', 'New Zealand': 'Oceania',
}

# Map countries to regions and create a 'Region' column
df['Region'] = df['Country Name'].map(country_to_continent)

# Handle any missing regions (countries not in the dictionary)
df.dropna(subset=['Region'], inplace=True)

# Group by region and year, then calculate the mean for each group
regional_trends = df.groupby(['Region', 'Year']).agg({
    'Employment Sector: Agriculture': 'mean',
    'Employment Sector: Industry': 'mean',
    'Employment Sector: Services': 'mean',
    'GDP (in USD)': 'mean'
}).reset_index()

# Filter for the regions you want to compare
comparison_regions = ['Africa', 'Asia', 'Europe']
regional_df = regional_trends[regional_trends['Region'].isin(comparison_regions)]

# Plotting the comparisons
plt.figure(figsize=(15, 10))

# Agriculture Dependency Decline
plt.subplot(3, 1, 1)
sns.lineplot(data=regional_df, x='Year', y='Employment Sector: Agriculture', hue='Region')
plt.title('Agriculture Sector Employment Decline (1991-2022)')
plt.ylabel('Agriculture Employment (%)')

# Services Sector Rise
plt.subplot(3, 1, 2)
sns.lineplot(data=regional_df, x='Year', y='Employment Sector: Services', hue='Region')
plt.title('Services Sector Employment Rise (1991-2022)')
plt.ylabel('Services Employment (%)')

# GDP Growth
plt.subplot(3, 1, 3)
sns.lineplot(data=regional_df, x='Year', y='GDP (in USD)', hue='Region')
plt.title('GDP Growth (1991-2022)')
plt.ylabel('Average GDP (USD)')
plt.tight_layout()
plt.show()