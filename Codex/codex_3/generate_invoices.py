import os
import random
from datetime import date

# Data for variety
vendors = ["Apex Solutions", "Nebula Consulting", "Ironclad Security", "Vertex Media", "Quantum Systems"]
services = ["Infrastructure Audit", "API Integration", "Cloud Storage (Annual)", "Custom Software Dev", "Maintenance Tier 3"]
rates = [75, 125, 250, 500]

# Create the directory if it doesn't exist
folder = "Invoices_Exercise"
os.makedirs(folder, exist_ok=True)

for year in range(2016, 2026):
    for i in range(1, 3):
        # Generate varied metadata
        inv_id = f"INV-{year}-00{i}"
        month = random.randint(1, 12)
        day = random.randint(1, 28)
        inv_date = date(year, month, day)
        vendor = random.choice(vendors)
        
        # Financials
        qty = random.randint(1, 40)
        rate = random.choice(rates)
        subtotal = qty * rate
        tax = round(subtotal * 0.08, 2)
        total = subtotal + tax
        
        content = f"""
--------------------------------------------------
INVOICE: {inv_id}
DATE: {inv_date.strftime('%B %d, %Y')}
--------------------------------------------------
VENDOR:
{vendor}
123 Enterprise Way, Tech City

BILL TO:
Rashad Ferguson
Ferguson AI Enterprises
--------------------------------------------------
DESCRIPTION                      QTY     RATE      TOTAL
{random.choice(services).ljust(30)} {qty}      ${rate}.00   ${subtotal:,.2f}
--------------------------------------------------
SUBTOTAL: ${subtotal:,.2f}
TAX (8%): ${tax:,.2f}
TOTAL DUE: ${total:,.2f}

STATUS: PAID
--------------------------------------------------
"""
        # Save the file
        file_path = os.path.join(folder, f"{inv_id}.txt")
        with open(file_path, "w") as f:
            f.write(content.strip())

print(f"Success: 20 invoices generated in '{folder}'")