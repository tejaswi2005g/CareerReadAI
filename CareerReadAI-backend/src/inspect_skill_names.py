from pathlib import Path

import pandas as pd

DEMAND_PATH = Path(
    "data/processed/technical_skill_demand.csv"
)

SUPPLY_PATH = Path(
    "data/processed/skill_supply.csv"
)


demand = pd.read_csv(DEMAND_PATH)
supply = pd.read_csv(SUPPLY_PATH)


print("===== DEMAND SKILLS =====")
for skill in demand["skill_name"].dropna():
    print(skill)


print()
print("===== SUPPLY SKILLS =====")
for skill in supply["skill_name"].dropna():
    print(skill)