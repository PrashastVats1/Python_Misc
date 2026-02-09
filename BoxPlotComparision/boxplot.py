import matplotlib.pyplot as plt
import numpy as np
import re

def parse_time_list(data_list):
    """
    Converts a list of time strings (like '0.5s', '500ms', or raw numbers) to seconds.
    Assumes raw numbers are in milliseconds.
    """
    converted = []
    for value in data_list:
        value = value.strip().lower()
        if 'ms' in value:
            num = float(re.sub('[^0-9.]', '', value))
            converted.append(num / 1000)  # Convert ms to s
        elif 's' in value:
            num = float(re.sub('[^0-9.]', '', value))
            converted.append(num)
        else:
            num = float(value)  # Assume raw numbers are in ms
            converted.append(num / 1000)
    return converted

def add_stats(ax, data, x_pos):
    """
    Annotate boxplot with mean, quartiles, min, max, and count,
    staggered to avoid overlapping text.
    """
    q1 = np.percentile(data, 25)
    q3 = np.percentile(data, 75)
    median = np.median(data)
    mean = np.mean(data)
    min_val = np.min(data)
    max_val = np.max(data)
    count = len(data)

    # Adjusted offsets to prevent label overlapping
    offsets = {
        'mean': 0.015,
        'median': -0.015,
        'q1': -0.035,
        'q3': 0.035,
        'min': -0.06,
        'max': 0.06,
        'count': 0.1
    }

    ax.text(x_pos, mean + offsets['mean'], f"Mean: {mean:.2f}", color='red', fontsize=8, ha='center')
    ax.text(x_pos, median + offsets['median'], f"Q2: {median:.2f}", color='green', fontsize=8, ha='center')
    ax.text(x_pos, q1 + offsets['q1'], f"Q1: {q1:.2f}", color='blue', fontsize=8, ha='center')
    ax.text(x_pos, q3 + offsets['q3'], f"Q3: {q3:.2f}", color='darkgreen', fontsize=8, ha='center')
    ax.text(x_pos, min_val + offsets['min'], f"Min: {min_val:.2f}", color='gray', fontsize=8, ha='center')
    ax.text(x_pos, max_val + offsets['max'], f"Max: {max_val:.2f}", color='black', fontsize=8, ha='center')
    ax.text(x_pos, max_val + offsets['count'], f"Count: {count}", fontsize=8, ha='center')

# === Example Data ===
plugin_data = """
0.98s
0.89s
0.88s
1.02s
1.02s
0.89s
0.92s
0.89s
0.89s
0.89s
1.00s
0.98s
0.97s
0.95s
0.88s
0.91s
1.00s
0.97s
1.00s
""".split()

vision_data = """
0.41s
0.42s
0.40s
0.38s
0.39s
0.44s
0.39s
0.42s
0.45s
0.38s
0.42s
0.41s
0.41s
0.50s
0.44s
0.40s
0.39s
0.39s
0.43s
0.40s
0.41s
0.40s
""".split()

# === Convert all to seconds ===
plugin_times = parse_time_list(plugin_data)
vision_times = parse_time_list(vision_data)

# === Create Boxplot ===
data = [plugin_times, vision_times]
labels = ['Printix Plugin', 'Printix Vision With Cache']

fig, ax = plt.subplots(figsize=(12, 8))  # increased vertical space
box = ax.boxplot(data, patch_artist=True, labels=labels, showmeans=True,
                 meanprops={"marker": "o", "markerfacecolor": "red"},
                 medianprops={"color": "black"})

# === Custom colors for boxes ===
colors = ['skyblue', 'lightgreen']
for patch, color in zip(box['boxes'], colors):
    patch.set_facecolor(color)

# === Add annotations ===
for i, dataset in enumerate(data, start=1):
    add_stats(ax, dataset, x_pos=i)

# === Annotate outliers ===
# === Annotate outliers with staggered vertical offset ===
for i, flier in enumerate(box['fliers']):
    y_data = flier.get_ydata()
    x_pos = flier.get_xdata()[0] if len(flier.get_xdata()) > 0 else (i + 1)

    # Sort the outlier values so we can stagger them in order
    sorted_y = sorted(y_data)
    for j, y in enumerate(sorted_y):
        # Alternate the offset direction to reduce overlap
        offset = (j % 5 - 2) * 0.015  # Generates a stagger pattern like -0.03, -0.015, 0, 0.015, 0.03
        ax.text(x_pos + 0.05, y + offset, f"{y:.2f}s", fontsize=8, color='purple',
                ha='left', va='center')

# === Plot formatting ===
ax.set_title("Show Auth Screen Time Comparison", fontsize=16)
ax.set_ylabel("Response Time (s)", fontsize=12)
ax.grid(True, axis='y')
# === Print Summary Statistics to Console ===
for label, dataset in zip(labels, data):
    q1 = np.percentile(dataset, 25)
    q3 = np.percentile(dataset, 75)
    median = np.median(dataset)
    mean = np.mean(dataset)
    min_val = np.min(dataset)
    max_val = np.max(dataset)
    count = len(dataset)

    print(f"\n=== {label} ===")
    print(f"Count : {count}")
    print(f"Min   : {min_val:.2f}s")
    print(f"Q1    : {q1:.2f}s")
    print(f"Median: {median:.2f}s")
    print(f"Q3    : {q3:.2f}s")
    print(f"Max   : {max_val:.2f}s")
    print(f"Mean  : {mean:.2f}s")

plt.tight_layout()
plt.savefig("show_auth_screen_printix_boxplot.png", dpi=300)
plt.show()
