import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
os.makedirs("plots", exist_ok=True)

file_path = r"C:\Users\Biju K\Desktop\Wizklub\7th\intelligent_streetlight_dataset_with_LDR.csv"
df = pd.read_csv(file_path) 
sns.set(style="whitegrid")
avg_energy_per_street = df.groupby("Street ID")["Energy Consumption (kWh)"].mean().sort_values(ascending=False)
print("Average Energy Consumption per Street:/n", avg_energy_per_street)

plt.figure(figsize=(10, 6))
avg_energy_per_street.plot(kind="bar", color="skyblue")
plt.title("Average Energy Consumption per Street")
plt.ylabel("Energy Consumption (kWh)")
plt.xlabel("Street ID")
plt.tight_layout()
plt.savefig("plots/avg_energy_per_street.png")
plt.show()