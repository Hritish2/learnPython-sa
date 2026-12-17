import numpy as np
import pandas as pd

data = {
    "student_id": [1, 2, 3, 4, 5],
    "name": ["Ram", "Shyam", "Hari", "Gita", "Sita"],
    "attendance percentage": [95, 85, 90, 80, 75],
    "score": [90, 85, 95, 80, 55],
    "passed": [True, True, True, False, False]
}

df = pd.DataFrame(data)

first_three = df.head(3)
print("---first three data----")
print(first_three)

data_shape = df.shape
print("---shape of data----")
print(data_shape)

name_attendance = df[["name", "attendance percentage"]]
print("taking only name and attendance")
print(name_attendance)

low_attendance = df[df["attendance percentage"]<80]
print("-----low attendance----")
print(low_attendance)

