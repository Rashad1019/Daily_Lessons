# 🎓 Lab: Mastering "Mid-Turn Steering" in AI Workflows

### **Overview**
In traditional computing, once you start a process, you either wait for it to finish or kill it and start over. **Mid-Turn Steering** allows you to change the AI's logic, filters, or output format *while* it is actively working.

---

## 🛠️ Step 1: The Environment Setup (The "Mess")
Before we can steer, we need data. We will create 20 invoice files spanning from 2016 to 2025.

**The Setup Script (`setup_lab.py`):**
1. Create a folder on your desktop named `AI_Lab`.
2. Save the following code as `setup_lab.py` inside that folder.
3. Run it via your terminal: `python setup_lab.py`

```python
import os
from datetime import date

folder = "Invoices_Data"
os.makedirs(folder, exist_ok=True)

for year in range(2016, 2026):
    for i in range(1, 3):
        file_name = f"INV_{year}_{i}.txt"
        with open(os.path.join(folder, file_name), "w") as f:
            f.write(f"INVOICE ID: {year}-00{i}\n")
            f.write(f"DATE: {year}-05-20\n")
            f.write(f"VENDOR: Global Systems Inc.\n")
            f.write(f"TOTAL: $1250.00\n")
            f.write(f"STATUS: UNPAID")

print(f"✅ Created 20 files in /{folder}")