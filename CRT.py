import pandas as pd
import numpy as np
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt
import seaborn as sns

# --- Data Loading and Preprocessing (One Time) ---
url = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vSnzGS7nvHsNGDtKghjfAugsNKoJ0_VqxG1MWjP0h04CqYZUZIcXnCE1bXwAhOYpesMUYiR0usDHglF/pub?output=csv'
df = pd.read_csv(url)

# Clean and create necessary columns
df['GDP (in USD)'] = pd.to_numeric(df['GDP (in USD)'], errors='coerce')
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
df_clean = df.dropna()

# --- 1. Correlation Analysis ---
print("--- Correlation Analysis ---")
# GDP vs. Unemployment
gdp_unemployment_corr = df_clean[['GDP (in USD)', 'Unemployment Rate']].corr().iloc[0, 1]
print(f"Correlation between GDP and Unemployment Rate: {gdp_unemployment_corr:.2f}")

# Agriculture Employment vs. GDP per capita
gdp_agri_corr = df_clean[['GDP (in USD)', 'Employment Sector: Agriculture']].corr().iloc[0, 1]
print(f"Correlation between GDP and Agriculture Employment: {gdp_agri_corr:.2f}")

# Visualize the correlations with scatter plots
plt.style.use('seaborn-v0_8-whitegrid')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
sns.scatterplot(data=df_clean, x='GDP (in USD)', y='Unemployment Rate', ax=ax1, alpha=0.6)
ax1.set_title('GDP vs. Unemployment Rate')
ax1.set_xscale('log')
sns.scatterplot(data=df_clean, x='Employment Sector: Agriculture', y='GDP (in USD)', ax=ax2, alpha=0.6)
ax2.set_title('Agriculture Employment vs. GDP')
ax2.set_yscale('log')
plt.tight_layout()
plt.show()

# --- 2. Regression Modeling (Corrected Version) ---
print("\n--- Regression Modeling ---")
# Model 1: Predict GDP using only the Services sector
# The Services sector is the most statistically significant predictor in the old output.
model1 = smf.ols('Q("GDP (in USD)") ~ Q("Employment Sector: Services")', data=df_clean).fit()
print("Model 1: Predicting GDP with Services Sector")
print(model1.summary())
print("-" * 50)

# Model 2: Predict unemployment using only GDP
# GDP is a very strong and reliable single predictor for unemployment.
model2 = smf.ols('Q("Unemployment Rate") ~ Q("GDP (in USD)")', data=df_clean).fit()
print("Model 2: Predicting Unemployment with GDP")
print(model2.summary())

# --- 3. Time-Series Forecasting ---
print("\n--- Time-Series Forecasting ---")
# Forecast unemployment for Africa up to 2030
africa_df = df_clean[df_clean['Region'] == 'Africa']
africa_unemployment = africa_df.groupby('Year')['Unemployment Rate'].mean().reset_index()
x_africa = africa_unemployment['Year']
y_africa = africa_unemployment['Unemployment Rate']
model_africa = np.poly1d(np.polyfit(x_africa, y_africa, 1))
forecast_years = np.arange(1991, 2031)
forecasted_unemployment = model_africa(forecast_years)
plt.figure(figsize=(10, 6))
plt.scatter(x_africa, y_africa, label='Historical Data', color='blue')
plt.plot(forecast_years, forecasted_unemployment, color='red', linestyle='--', label='Forecast')
plt.title('Unemployment Rate Forecast for Africa (1991-2030)')
plt.xlabel('Year')
plt.ylabel('Average Unemployment Rate (%)')
plt.legend()
plt.grid(True)
plt.show()

# Predict when agriculture will drop below 20% in Nigeria
nigeria_df = df_clean[df_clean['Country Name'] == 'Nigeria']
nigeria_agriculture = nigeria_df[['Year', 'Employment Sector: Agriculture']].dropna()
x_nigeria = nigeria_agriculture['Year']
y_nigeria = nigeria_agriculture['Employment Sector: Agriculture']
model_nigeria = np.poly1d(np.polyfit(x_nigeria, y_nigeria, 1))
plt.figure(figsize=(10, 6))
plt.scatter(x_nigeria, y_nigeria, label='Historical Data', color='blue')
plt.plot(x_nigeria, model_nigeria(x_nigeria), color='red', linestyle='--', label='Trend Line')
predicted_year = (20 - model_nigeria.c[1]) / model_nigeria.c[0]
plt.axhline(y=20, color='gray', linestyle='-.', label='20% Threshold')
plt.axvline(x=predicted_year, color='green', linestyle=':', label=f'Predicted Year: {predicted_year:.0f}')
plt.title('Nigeria Agriculture Employment Trend')
plt.xlabel('Year')
plt.ylabel('Agriculture Employment (%)')
plt.legend()
plt.grid(True)
plt.show()
print(f"\nBased on the current trend, agriculture employment in Nigeria is predicted to drop below 20% in the year {predicted_year:.0f}.")