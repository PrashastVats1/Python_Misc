import numpy as np
import matplotlib.pyplot as plt

# Raw data as a string
raw_data = """
0.30s 0.27s 0.30s 0.19s 0.25s 0.29s 0.20s 0.19s 0.33s 0.25s 0.24s 0.22s 0.22s 0.19s 0.31s 0.33s 0.36s 0.22s 0.20s 0.25s
0.25s 0.56s 0.19s 0.27s 0.22s 0.26s 0.20s 0.28s 0.22s 0.20s 0.20s 0.39s 0.24s 0.31s 0.34s 0.23s 0.57s 0.25s 0.22s 0.34s
0.24s 0.22s 0.29s 0.27s 0.30s 0.22s 0.26s 0.23s 0.57s 0.30s 0.28s 0.32s 0.35s 0.23s 0.26s 0.27s 0.27s 0.19s 0.20s 0.26s
0.56s 0.22s 0.21s 0.21s 0.19s 0.20s 0.23s 0.24s 0.30s 0.20s 0.33s 0.24s 0.22s 0.21s 0.23s 0.20s 0.59s 0.32s 0.55s 0.21s
0.25s 0.21s 0.22s 0.20s 0.31s 0.58s 0.22s 0.27s 0.24s 0.22s 0.23s 0.21s 0.24s 0.28s 0.25s 0.23s
"""

# Clean and convert to float
time_data = [float(x.replace('s', '')) for x in raw_data.split()]

# Calculate boxplot statistics
q1 = np.percentile(time_data, 25)
q3 = np.percentile(time_data, 75)
iqr = q3 - q1
median = np.median(time_data)
mean = np.mean(time_data)
std_dev = np.std(time_data)
minimum = np.min(time_data)
maximum = np.max(time_data)
lower_whisker = max(minimum, q1 - 1.5 * iqr)
upper_whisker = min(maximum, q3 + 1.5 * iqr)
non_outliers = [x for x in time_data if lower_whisker <= x <= upper_whisker]
outliers = [x for x in time_data if x < lower_whisker or x > upper_whisker]
sample_size = len(time_data)

# Display all computed stats
print("=== Descriptive Statistics ===")
print(f"Sample Size     : {sample_size}")
print(f"Minimum         : {minimum:.2f}")
print(f"Q1 (25th pct)   : {q1:.2f}")
print(f"Median (Q2)     : {median:.2f}")
print(f"Q3 (75th pct)   : {q3:.2f}")
print(f"Maximum         : {maximum:.2f}")
print(f"IQR             : {iqr:.2f}")
print(f"Mean            : {mean:.2f}")
print(f"Std Deviation   : {std_dev:.2f}")
print(f"Lower Whisker   : {lower_whisker:.2f}")
print(f"Upper Whisker   : {upper_whisker:.2f}")
print(f"Outliers        : {outliers}")
print(f"Non-outlier Range: ({lower_whisker:.2f}, {upper_whisker:.2f})")

# Plotting the boxplot
plt.figure(figsize=(6, 8))
plt.boxplot(time_data, vert=True, patch_artist=True,
            boxprops=dict(facecolor="#4a90e2", alpha=0.7))
plt.title("Box Plot of Time Data")
plt.ylabel("Time (seconds)")

# Save the plot
plt.savefig("time_data_boxplot.png", dpi=300, bbox_inches='tight')

# Show the plot
plt.show()
