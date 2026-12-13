import pandas as pd
import numpy as np

students = pd.DataFrame({
    "Student_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110,
                   103, 111, 112, 113, 114],

    "Name": ["Ali", "Ahmed", "Sara", "Usman", "Fatima",
             "Hassan", "Ayesha", "Bilal", "Zain", "Hira",
             "Sara", "Hamza", "Maryam", "Omar", "Noor"],

    "Age": [20, 21, np.nan, 19, 22, 20, 21, 23, 19, 20,
            np.nan, 22, 21, 20, 24],

    "Department": ["IT", "CS", "AI", "IT", "CS", "AI", "IT",
                   "CS", "AI", "IT", "AI", "CS", "IT", "AI", "CS"],

    "City": ["Lahore", "Karachi", "Islamabad", "Lahore",
             "Karachi", "Islamabad", "Lahore", "Karachi",
             "Islamabad", "Lahore", "Islamabad", "Karachi",
             "Lahore", "Islamabad", "Karachi"],

    "Gender": ["Male", "Male", "Female", "Male", "Female",
               "Male", "Female", "Male", "Male", "Female",
               "Female", "Male", "Female", "Male", "Female"]
})

academic = pd.DataFrame({
    "Student_ID": [101, 102, 103, 104, 105, 106, 107, 108,
                   109, 110, 111, 112, 113, 114],

    "Math": [85, 78, 92, 45, 88, np.nan, 76, 90,
             55, 95, 82, 89, 67, 91],

    "Python": [90, 82, 95, 50, 91, 85, np.nan, 88,
               60, 98, 87, 92, 70, 94],

    "Statistics": [88, 80, 94, 48, 85, 79, 74, 92,
                   58, 96, 84, 90, 68, np.nan],

    "Attendance": [95, 85, 98, 60, 90, 75, 80, 92,
                   65, 99, 88, 95, np.nan, 97]
})

fees = pd.DataFrame({
    "Student_ID": [101, 102, 103, 104, 105, 106, 107,
                   108, 109, 110, 111, 112, 113, 114],

    "Total_Fee": [100000, 100000, 120000, 100000, 120000,
                  120000, 100000, 120000, 120000, 100000,
                  120000, 100000, 100000, 120000],

    "Paid_Fee": [100000, 80000, 120000, 50000, 120000,
                 90000, 100000, 120000, 60000, 100000,
                 120000, 70000, 100000, 120000],

    "Payment_Status": ["Paid", "Pending", "Paid", "Pending",
                       "Paid", "Pending", "Paid", "Paid",
                       "Pending", "Paid", "Paid", "Pending",
                       "Paid", "Paid"]
})


#-------------STAGE 1-------------


# Problem 1

print("Print the first and last 5 records ")
print(" ")

print("----------------------Students Data------------------------")
print(students.head())
print(students.tail())

print("---------------------Academic Data-------------------------")
print(academic.head())
print(academic.tail())

print("----------------------Fees Data----------------------------")
print(fees.head())
print(fees.tail())

# Problem 2

print(" ")
print("Find the number of rows and columns ")
print(" ")

print("Students :", students.shape)
print("Academia : ", academic.shape)
print("Fees : ", fees.shape)

#Problem 3

print(" ")
print("Display Column Names and datatypes")
print(" ")

print("Students Columns : ", students.columns )
print("Students data type : ", students.dtypes)
print(" ")

print("Academia Columns : ", students.columns )
print("Academia data type : ", students.dtypes)
print(" ")

print("Fees Columns : ", students.columns )
print("Fees data type : ", students.dtypes)
print(" ")

#Problem 4

print(" ")
print("Generate Statistical Summaries")
print(" ")

print("Students Summary")
print(" ")
print(students.describe)

print(" ")
print("Academia Summary")
print(" ")
print(academic.describe)

print(" ")
print("Fees Summary")
print(" ")
print(fees.describe)

#Problem 5

print(" ")
print("Find Unique values in the data")
print(" ")

print("Unique Student IDs")
print(" ")
print(students["Student_ID"].unique())
print("No of unique student ids : ", students["Student_ID"].nunique())

print("Unique Departments")
print(" ")
print(students["Department"].unique())
print("No of unique student ids : ", students["Department"].nunique())

#Problem 6

print("\nStudents Missing Value")
print(students.isnull().sum())

print("\nAcademia Missing Value")
print(academic.isnull().sum())

print("\nFees Missing Value")
print(fees.isnull().sum())


#-------------STAGE 2-------------


#Problem 7

duplicates = students[(students.duplicated(
    subset=["Student_ID"],keep = False))]
print("Duplicates : ",duplicates)

#Problem 8

duplicates.drop_duplicates(
    subset=["Student_ID"],
    keep="first",
    inplace=True
)
print(students)

#Problem 9

columns = ["Age", "Math", "Python", "Statistics", "Attendance"]

for column in columns:
    if column == "Age":
        print(column, ":", students[column].isnull().sum())
    else:
        print(column, ":", academic[column].isnull().sum())

#Problem 10

median_age = students["Age"].median()
students["Age"] = students["Age"].fillna(median_age)
print(students["Age"])

#Problem 11

academic["Math"] = academic["Math"].fillna(
    academic["Math"].mean()
)
academic["Python"] = academic["Python"].fillna(
    academic["Python"].mean()
)
academic["Statistics"] = academic["Statistics"].fillna(
    academic["Statistics"].mean()
)
print(academic.isnull().sum())

#Problem 12

attendance_median = academic["Attendance"].median()
academic["Attendance"] = academic["Attendance"].fillna(
    attendance_median
)
print(academic["Attendance"])

#Problem 13

print("Remaining Student Duplicates:")
print(students.duplicated(subset=["Student_ID"]).sum())
print("Remaining Academic Duplicates:")
print(academic.duplicated(subset=["Student_ID"]).sum())

#Problem 14

students["Age"] = students["Age"].astype(int)
academic[["Math", "Python", "Statistics", "Attendance"]] = (
    academic[["Math", "Python", "Statistics", "Attendance"]].astype(float)
)
fees[["Total_Fee", "Paid_Fee"]] = (
    fees[["Total_Fee", "Paid_Fee"]].astype(int)
)
print(students.dtypes)
print(academic.dtypes)
print(fees.dtypes)


#-------------STAGE 3-------------


#Problem 15

df = pd.merge(
    students,
    academic,
    on="Student_ID",
    how="inner"
)
df = pd.merge(
    df,
    fees,
    on="Student_ID",
    how="inner"
)
print(df.head())
print(df.shape)

df["Total_Marks"] = (
    df["Math"] +
    df["Python"] +
    df["Statistics"]
)
print(df[["Name", "Total_Marks"]])

#Problem 16

df["Average_Marks"] = df["Total_Marks"] / 3
print(df[["Name", "Average_Marks"]])

#Problem 17

df["Result"] = df["Average_Marks"].apply(
    lambda x: "Pass" if x >= 50 else "Fail"
)
print(df[["Name", "Average_Marks", "Result"]])

#Problem 18

conditions = [
    df["Average_Marks"] >= 90,
    df["Average_Marks"] >= 75,
    df["Average_Marks"] >= 60
]
choices = [
    "Excellent",
    "Good",
    "Average"
]
df["Performance"] = np.select(
    conditions,
    choices,
    default="Poor"
)
print(df[["Name", "Average_Marks", "Performance"]])

#Problem 19

df["Remaining_Fee"] = (
    df["Total_Fee"] - df["Paid_Fee"]
)
print(df[["Name", "Total_Fee", "Paid_Fee", "Remaining_Fee"]])

#Problem 20

df["Fee_Status"] = df["Remaining_Fee"].apply(
    lambda x: "Paid" if x == 0 else "Pending"
)
print(df[["Name", "Remaining_Fee", "Fee_Status"]])


#-------------STAGE 3-------------



#Problem 21

result = df[["Name", "Department", "Average_Marks"]]
print(result)

#Problem 22

high_performers = df[df["Average_Marks"] > 80]
print(high_performers[["Name", "Average_Marks"]])

#Problem 23

eligible_students = df[
    (df["Result"] == "Pass") &
    (df["Attendance"] > 85)
]
print(eligible_students[["Name", "Result", "Attendance"]])

#Problem 24

female_it = df[
    (df["Gender"] == "Female") &
    (df["Department"] == "IT")
]
print(female_it[["Name", "Gender", "Department"]])

#Problem 25

average_students = df[
    df["Average_Marks"].between(70, 90)
]
print(average_students[["Name", "Average_Marks"]])

#Problem 26

selected_departments = df[
    df["Department"].isin(["IT", "AI"])
]
print(selected_departments[["Name", "Department"]])

#Problem 27

top_students = df.sort_values(
    by="Average_Marks",
    ascending=False
).head(5)
print(top_students[["Name", "Department", "Average_Marks"]])
