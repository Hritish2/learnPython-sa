import numpy as np
import pandas as pd

data = {
    "name": ["Ram", "Shyam", "Hari", "Gita", "Sita"],
    "score": [90, 85, 95, 80, 55],
    "passed": [True, True, True, False, False]
}

df = pd.DataFrame(data)

print ("---- DataFrame Head (First 3 Rows) ----")
print (df.head(3))

print ("\n---- summary info ----")
print (df.info())

print ("---- summary statistics ----")
print (df.describe())