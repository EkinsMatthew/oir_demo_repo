import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from datetime import datetime, timezone

plt.style.use("Solarize_Light2")

# Load a sample dataset straight from seaborn's standard library
penguins: pd.DataFrame = sns.load_dataset("penguins").loc[
    lambda x: ~x["bill_length_mm"].isnull()
]  # type:ignore

# Print out some basic info
print(penguins.info())
print(penguins.sample(5))

print(
    penguins.groupby(["species", "sex"])[
        [
            "bill_length_mm",
            "bill_depth_mm",
            "flipper_length_mm",
            "body_mass_g",
        ]
    ].mean()
)

# Visualize this data
axes: list[Axes]
fig, axes = plt.subplots(1, 2, figsize=(24, 10))

colors = plt.rcParams["axes.prop_cycle"].by_key()["color"]

# Histograms
ax1 = axes[0]
ax1.hist(
    penguins.loc[lambda x: x["sex"] == "Male"]["body_mass_g"],
    bins=10,
    label="Male",
    alpha=0.7, color=colors[3]
)
ax1.hist(
    penguins.loc[lambda x: x["sex"] == "Female"]["body_mass_g"],
    bins=10,
    label="Female",
    alpha=0.7, color=colors[0]
)

ax1.set_title("Histograms of Penguin Body Mass by Gender")
ax1.set_xlabel("Penguin Body Mass (grams)")
ax1.set_ylabel("Count")
ax1.legend()

# Scatterplot
ax2 = axes[1]

ax2.scatter(penguins["flipper_length_mm"], penguins["body_mass_g"], color=colors[1])

ax2.set_title(
    "Scatterplot of Relationship between\nFlipper Length and Penguin Body Mass"
)
ax2.set_xlabel("Flipper Length (milimeters)")
ax2.set_ylabel("Penguin Body Mass (grams)")

utc_now = datetime.now(timezone.utc).strftime('%Y-%m-%d_%H-%M-%S')
fig.savefig(f'./output/penguin_chart_{utc_now}.svg')
