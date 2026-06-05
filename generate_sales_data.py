import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Parameters
start_date = '2022-01-01'
end_date = '2024-12-31'
np.random.seed(42)  # for reproducibility

# Create date range
dates = pd.date_range(start=start_date, end=end_date, freq='D')
n = len(dates)

# Base trend: sales grow slowly over time (0.02 per day)
trend = np.linspace(100, 200, n)

# Weekly seasonality: higher on weekends (Saturday=1.2x, Sunday=1.1x)
day_of_week = dates.dayofweek
weekly_factor = np.ones(n)
weekly_factor[day_of_week == 5] = 1.2   # Saturday
weekly_factor[day_of_week == 6] = 1.1   # Sunday

# Monthly seasonality: e.g., higher mid-month, lower at start/end
monthly_factor = 1 + 0.1 * np.sin(2 * np.pi * dates.day / 30)

# Yearly seasonality: summer peak (July/August) and winter trough (January)
month = dates.month
yearly_factor = 1 + 0.15 * np.sin(2 * np.pi * (month - 7) / 12)  # peak in July

# Random noise (10% relative)
noise = np.random.normal(1, 0.1, n)

# Combine components
sales = trend * weekly_factor * monthly_factor * yearly_factor * noise
sales = np.maximum(0, sales).round(0).astype(int)  # no negative, integer sales

# Create DataFrame
df = pd.DataFrame({'date': dates, 'sales': sales})

# Save to data/ folder
df.to_csv('data/sales_data.csv', index=False)
print(f"Saved {len(df)} rows to data/sales_data.csv")
print(df.head())