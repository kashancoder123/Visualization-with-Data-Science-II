# Import libraries
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Create simple time and velocity data
data = {
    "Time (seconds)": [0, 1, 2, 3, 4, 5],  # Fixed typo here
    "Velocity (m/s)": [0, 2, 4, 6, 8, 10]
}

# Make a DataFrame
df = pd.DataFrame(data)

# Set Seaborn style
sns.set_style("whitegrid")  # Fixed style setting

# Plot the line graph
plt.figure(figsize=(8, 5))
sns.lineplot(x="Time (seconds)", y="Velocity (m/s)", data=df, marker='o')

# Add title and labels
plt.title("Time vs. Velocity")
plt.xlabel("Time (seconds)")
plt.ylabel("Velocity (m/s)")

# Show the graph 
plt.show()
