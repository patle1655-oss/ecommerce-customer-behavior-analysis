import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("charts", exist_ok=True)


# ===== STEP 1: Data Loading & Exploration =====
df = pd.read_csv(r"C:\Users\User\Documents\events_project_ python\data\events.csv")

print(df.head())
print(df.shape)
df.info()
print(df.isnull().sum())


# ===== STEP 2: Data Cleaning =====
print(df['event'].value_counts())

print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()

df['time'] = pd.to_datetime(df['timestamp'], unit='ms')

print("Start:", df['time'].min())
print("End:", df['time'].max())
print("Unique visitors:", df['visitorid'].nunique())
print("Unique items:", df['itemid'].nunique())


# ===== STEP 3: Data Analysis =====
print(df['event'].value_counts())

# ===== TOP 10 MOST VIEWED PRODUCTS =====

top_items = df[df['event'] == 'view']['itemid'].value_counts().head(10)

print("\nTop 10 Most Viewed Products:")
print(top_items)

events_per_visitor = df['visitorid'].value_counts().head(10)
print(events_per_visitor)

print(df.groupby('event')['itemid'].nunique())


# ===== STEP 4: Time-based Analysis =====
df['date'] = df['time'].dt.date
daily_events = df.groupby('date').size()
print(daily_events)

df['hour'] = df['time'].dt.hour
hourly_events = df.groupby('hour').size()
print(hourly_events)

df['weekday'] = df['time'].dt.dayofweek
weekday_events = df.groupby('weekday').size()
print(weekday_events)


# ===== STEP 5: Funnel Analysis =====
visitors_by_event = df.groupby('event')['visitorid'].nunique()
print(visitors_by_event)

views = visitors_by_event.get('view', 0)
carts = visitors_by_event.get('addtocart', 0)
buys = visitors_by_event.get('transaction', 0)

print("View se Cart:", round(carts / views * 100, 2), "%")
print("Cart se Purchase:", round(buys / carts * 100, 2), "%")
print("View se Purchase:", round(buys / views * 100, 2), "%")


# ===== STEP 6: Charts =====
# 1. Event count (bar chart)
df['event'].value_counts().plot(kind='bar', title='Events ki ginti')
plt.xlabel('Event')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig("charts/chart1_events.png")
plt.show()

# 2. Din ke hisaab se events (line chart)
daily_events.plot(title='Din ke hisaab se events')
plt.xlabel('Date')
plt.ylabel('Events')
plt.tight_layout()
plt.savefig("charts/chart2_daily.png")
plt.show()

# 3. Ghante ke hisaab se events (bar chart)
hourly_events.plot(kind='bar', title='Ghante ke hisaab se events')
plt.xlabel('Hour')
plt.ylabel('Events')
plt.tight_layout()
plt.savefig("charts/chart3_hourly.png")
plt.show()

# 4. Top 10 Most Viewed Products
top_items.plot(kind='bar', figsize=(10, 5), title='Top 10 Most Viewed Products')

plt.xlabel('Product ID')
plt.ylabel('Number of Views')
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/chart4_top_products.png")
plt.show()

