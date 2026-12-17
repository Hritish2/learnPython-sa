import numpy as np

temp_celsius = np.array([0, 10, 20, 30, 40])

farenheit = (temp_celsius * 9/5) + 32

print("Celsius temperatures:", temp_celsius)
print("Fahrenheit temperatures:", farenheit)