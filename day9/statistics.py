import numpy as np
import pandas as pd

temp_celsius = np.array([0, 10, 20, 30, 40])

average_temp = np.mean(temp_celsius)
print("Average temperature in Celsius:", average_temp)

min_temp = np.min(temp_celsius)
print("Minimum temperature in Celsius:", min_temp)

max_temp = np.max(temp_celsius)
print("Maximum temperature in Celsius:", max_temp)

standard_deviation = np.std(temp_celsius)
print(f"Standard deviation of temperatures in Celsius: {standard_deviation:.2f}")