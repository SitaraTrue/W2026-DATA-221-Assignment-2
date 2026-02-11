'''
Question 5
Using student.csv:
- Create a new column grade_band:
    Low: grade <= 9
    Medium: grade 10-14
    High: grade >= 15
- Create a grouped summary table for each band showing:
    Number of students
    Average absences
    Percentage of students with internet access
- Save the table as student_bands.csv
'''
import pandas as pd

student_df = pd.read_csv("student.csv")

# Creates new list of grade bands depending on grades for each student
grade_bands = []
grade_list = list(student_df["grade"])

for grade in grade_list:
    if grade >= 15:
        grade_bands.append("High")
    elif grade >= 10:
        grade_bands.append("Medium")
    else:
        grade_bands.append("Low")

# Adds grade bands to dataframe
student_df["grade_bands"] = grade_bands

# Finds the number of students in each band
num_high = 0
num_medium = 0
num_low = 0
for band in grade_bands:
    if band == "High":
        num_high += 1
    elif band == "Medium":
        num_medium += 1
    else:
        num_low += 1

# Groups the data to find number of absences and students with internet per band
student_df_grouped = student_df.groupby(["grade_bands"]).sum()
print(student_df_grouped)

high_absences = student_df_grouped.loc["High", "absences"]
medium_absences =student_df_grouped.loc["Medium", "absences"]
low_absences = student_df_grouped.loc["Low", "absences"]

high_internet = student_df_grouped.loc["High", "internet"]
medium_internet = student_df_grouped.loc["Medium", "internet"]
low_internet = student_df_grouped.loc["Low", "internet"]

# Calculates the average absences and percent of students with internet
high_avg_absences = float(high_absences/num_high)
medium_avg_absences = float(medium_absences/num_medium)
low_avg_absences = float(low_absences/num_low)

high_pct_internet = float((high_internet/num_high)*100)
medium_pct_internet = float((medium_internet/num_medium)*100)
low_pct_internet = float((low_internet/num_low)*100)

# Creates new dataframe and converts to student_bands.csv
student_bands_df = {"Band": ["High", "Medium", "Low"],
                    "Number of Students": [num_high, num_medium, num_low],
                    "Average Absences": [high_avg_absences, medium_avg_absences, low_avg_absences],
                    "Percent with Internet": [high_pct_internet, medium_pct_internet, low_pct_internet]}

student_bands_df = pd.DataFrame(student_bands_df)
student_bands_df.to_csv("student_bands.csv")
