import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go

# -------------------- Load CSV --------------------
df = pd.read_csv("monthly_sales.csv")
df["Rolling_Avg"] = df["Sales"].rolling(3).mean()

# -------------------- Visualizations --------------------
# 1. Interactive Plotly Line Chart
fig = go.Figure()
fig.add_trace(go.Scatter(x=df["Month"], y=df["Sales"], mode='lines+markers', name='Sales'))
fig.add_trace(go.Scatter(x=df["Month"], y=df["Rolling_Avg"], mode='lines', name='3-Month Rolling Avg'))
fig.update_layout(title="Monthly Sales Trend", xaxis_title="Month", yaxis_title="Revenue")
fig.show()

# 2. Boxplot Distribution
plt.figure(figsize=(10,5))
sns.boxplot(x=df["Sales"], color="lightgreen")
plt.title("Sales Distribution Analysis")
plt.show()

# Best/Worst Month
best_month = df.loc[df["Sales"].idxmax()]
worst_month = df.loc[df["Sales"].idxmin()]
print("Best Month:", best_month["Month"], "Sales:", best_month["Sales"])
print("Worst Month:", worst_month["Month"], "Sales:", worst_month["Sales"])