'''
Question 6
Using crime.csv:
- Load the dataset into a pandas data frame
- Create a new column called risk based on ViolentCrimesPerPop:
    If ViolentCrimesPerPop >= .5, set risk = "High-Crime"
    Otherwise, risk = "LowCrime"
- Group the data by the risk column
- For each group, calculate the average value of PctUnemployed
- Print average unemployment rate for both HighCrime and LowCrime groups
  in a clear format
'''
import pandas as pd

# Reads csv as a data frame
crime_df = pd.read_csv("crime.csv")

# Creates matching risk band for each element in the dataset and counts population
violent_crime_list = list(crime_df["ViolentCrimesPerPop"])
risk_bands_list = []
high_crime_pop = 0
low_crime_pop = 0

for element in violent_crime_list:
    if element >= .5:
        risk_bands_list.append("HighCrime")
        high_crime_pop += 1
    else:
        risk_bands_list.append("LowCrime")
        low_crime_pop += 1

# Adds columns to the dataset
crime_df["risk"] = risk_bands_list

# Groups by risk
crime_df = crime_df.groupby(["risk"]).sum()
print(crime_df)

# Locates the sums of PctUnemployed
sum_unemployed_high_crime = crime_df.loc["HighCrime", "PctUnemployed"]
sum_unemployed_low_crime = crime_df.loc["LowCrime", "PctUnemployed"]

# Calculates averages and prints to the console
print(f"The average unemployment rate for the High Crime group is {(sum_unemployed_high_crime/high_crime_pop)}.")
print(f"The average unemployment rate for the Low Crime group is {(sum_unemployed_low_crime/low_crime_pop)}.")