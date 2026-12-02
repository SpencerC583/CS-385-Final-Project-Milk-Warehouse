import json
import random
from datetime import datetime, timedelta
from pathlib import Path

suppliers = [
    "Dairy Farms Co.", "Milk Inc.", "Local Organic", "Kemps",
    "Christensen Dairy", "Pica Pastures", "Schommer's Dairyland", "Krinke's Cows"
]
product_types = ["whole", "2%", "1%", "skim", "cream"]

batches = []
base_date = datetime(2008, 7, 9) # Our milk warehouse was, of course, founded on July 9, 2008.

#
#      No need to commit the milk_inventory.json file to GitHub
#

for _ in range(100): # Change this number to generate more or fewer batches
    temp = random.randint(33, 40) if random.random() < 0.85 else random.randint(41, 46)
    
    pasteurized = random.random() < 0.90
    
    prod_date = base_date + timedelta(days=random.randint(0, 12)) # Generates the production date within 12 days of the base_date
    
    batches.append({
        "supplier": random.choice(suppliers),
        "volume": random.choice([15, 25, 50, 75, 100, 120, 150, 200, 250]),
        "temperature_f": temp,
        "pasteurized": pasteurized,
        "product_type": random.choice(product_types),
        "production_date": prod_date.strftime("%Y-%m-%d")
    })

output_path = Path(__file__).parent / "milk_inventory.json" # Output file will be in the same directory as this script
with open(output_path, "w") as f:
    json.dump(batches, f, indent=2)

print(f"Generated {len(batches)} milk batches in {output_path}")