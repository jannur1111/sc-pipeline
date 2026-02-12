
# Simppeli source data generaattori demoa varten, luodaan halutut source taulut, jotka myöhemmin
# ladataan Snowflaken pronssitauluihin data/snowflake_load.py scriptillä


from faker import Faker
from datetime import datetime, timedelta
import pandas as pd
import random

fake = Faker()

def generate_organization(n=5):
    return pd.DataFrame({
        "organization_id": range(1, n+1)
    })

def generate_stores(org_df, n=30):
    return pd.DataFrame({
        "store_id": range(1, n+1),
        "organization_id": [random.choice(org_df["organization_id"]) for _ in range(n)],
        "store_name": [fake.company_suffix() + " Store" for _ in range(n)],
        "city": [fake.city() for _ in range(n)],
        "country": [fake.country() for _ in range(n)]
    })

def generate_equipment(n=20):
    types = ["Truck", "Van"]
    return pd.DataFrame({
        "equipment_id": range(1, n+1),
        "equipment_type": [random.choice(types) for _ in range(n)],
        "plate_number": [fake.license_plate() for _ in range(n)]
    })

def generate_delivery_routes(store_df, equipment_df, n=200):
    end_date = datetime.today()
    start_date = end_date - timedelta(days=180)  # past ~6 months
    return pd.DataFrame({
        "route_id": range(1, n+1),
        "store_id": [random.choice(store_df["store_id"]) for _ in range(n)],
        "equipment_id": [random.choice(equipment_df["equipment_id"]) for _ in range(n)],
        "planned_date": [fake.date_between(start_date=start_date, end_date=end_date) for _ in range(n)]
    })

def generate_deliveries_actual(stores_df, equipment_df, days=180, deliveries_per_store=(1, 3)):
    records = []
    end_date = datetime.strptime("28.02.2026", "%d.%m.%Y")
    start_date = end_date - timedelta(days=days)
    date_range = pd.date_range(start=start_date, end=end_date)

    delivery_id = 1
    for single_date in date_range:
        for _, store in stores_df.iterrows():
            # Random number of deliveries per store per day
            num_deliveries = random.randint(deliveries_per_store[0], deliveries_per_store[1])

            for _ in range(num_deliveries):
                equipment = equipment_df.sample(1).iloc[0]  # random equipment
                planned_datetime = datetime.combine(single_date, datetime.min.time()) + timedelta(
                    hours=random.randint(8, 17),  # deliveries between 8:00–17:00
                    minutes=random.randint(0, 59)
                )

                # Random delay: 80% on time, 20% late
                if random.random() < 0.2:
                    delay = random.randint(5, 200)  # minutes
                    status = "1"
                # Determine delay reason
                    delay_reason_choices = ["01", "02", "03", "04"]
                    delay_reason_probs = [0.12, 0.63, 0.15, 0.10]  # probabilities sum to 1
                    delay_reason = random.choices(delay_reason_choices, weights=delay_reason_probs, k=1)[0]
                else:
                    delay = 0
                    status = "2"
                    delay_reason = None

                actual_delivery_time = planned_datetime + timedelta(minutes=delay)

                records.append({
                    "delivery_id": delivery_id,
                    "store_id": store["store_id"],
                    "equipment_id": equipment["equipment_id"],
                    "planned_datetime": planned_datetime,
                    "actual_delivery_time": actual_delivery_time,
                    "status": status,
                    "delay_minutes": delay,
                    "delay_reason": delay_reason
                })
                delivery_id += 1

    return pd.DataFrame(records)

def generate_date_dim(start="2026-01-01", end="2026-12-31"):
    dates = pd.date_range(start=start, end=end)
    return pd.DataFrame({
        "date": dates,
        "year": dates.year,
        "month": dates.month,
        "day": dates.day,
        "weekday": dates.day_name()
    })

if __name__ == "__main__":
    org_df = generate_organization()
    store_df = generate_stores(org_df)
    equip_df = generate_equipment()
    
    # No need to generate route_df anymore
    deliveries_df = generate_deliveries_actual(store_df, equip_df)  

    date_df = generate_date_dim()

    org_df.to_csv("source_organization.csv", index=False)
    store_df.to_csv("source_stores.csv", index=False)
    equip_df.to_csv("source_equipment.csv", index=False)
    deliveries_df.to_csv("source_deliveries_actual.csv", index=False)
    date_df.to_csv("d_date.csv", index=False)

    print("All tables generated!")
