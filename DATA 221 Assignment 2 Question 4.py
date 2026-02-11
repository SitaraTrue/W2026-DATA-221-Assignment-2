'''
Question 4
Using student.csv
- Load the dataset into a DataFrame
- Filter students where studytime >= 3, internet = 1, absences <= 5
- Save the filtered data to high_engagement.csv
- Print the number of students saved and their average grades
'''
import pandas as pd

# Reads and filters student.csv data
student_df = pd.read_csv("student.csv")
student_df_filtered = student_df[
    (student_df["studytime"] >= 3) &
    (student_df["internet"] == 1) &
    (student_df["absences"] <= 5)]

# Saves filtered data to new csv and reads it
student_df_filtered.to_csv("high_engagement.csv")
high_engagement_df = pd.read_csv("high_engagement.csv")

# Uses dataframe to calculate number of students and average grade
average_grade = sum(high_engagement_df["grade"])/len(high_engagement_df)
print(f"There are {len(high_engagement_df)} students saved in the filtered data, and their average grade is {average_grade}.")