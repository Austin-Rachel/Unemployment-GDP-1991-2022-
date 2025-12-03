import pandas as pd
url = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vSnzGS7nvHsNGDtKghjfAugsNKoJ0_VqxG1MWjP0h04CqYZUZIcXnCE1bXwAhOYpesMUYiR0usDHglF/pub?output=csv'
df = pd.read_csv(url)
print(df.head()) #-> Display the first few rows to see the columns and a sample of the data (Well structured)
print(df.isnull().sum()) #-> Check for missing values in each column (No missing values)
print(df.info()) #-> Summary of the DataFrame (No missing values, correct data types)
print(f"Number of duplicate rows: {df.duplicated().sum()}") #-> Check for duplicate rows (No duplicates)
df = df.drop_duplicates() #-> Remove duplicate rows if any (Not needed)
print(df.describe()) #-> Get statistical summary of numerical columns (Values seem reasonable)
#Convert 'Date' column to datetime, coerce errors to NaT
















