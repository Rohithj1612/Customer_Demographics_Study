import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# 1. Load data
df = pd.read_csv("demographics_data.csv")

# 2. Set style
sns.set_theme(style="whitegrid")

# 3. Create a bar chart
plt.figure(figsize=(9, 5))
sns.barplot(
    data=df,
    x="City",
    y="Customer_Count",
    hue="City",
    palette="magma",
    legend=False,
)

# 4. Customize labels
plt.title("Customer Demographics Breakdown")
plt.xlabel("City")
plt.ylabel("Number of Customers")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# 5. Save chart image
plt.savefig("demographics_breakdown.png", bbox_inches="tight")
print("Analysis complete! Image saved as demographics_breakdown.png")