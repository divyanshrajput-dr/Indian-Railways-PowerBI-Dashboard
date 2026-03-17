import pandas as pd
import glob
import os

# Step 1: Load all extracted CSVs
files = glob.glob("necessary_table_*.csv")

final_list = []

for file in files:
    df = pd.read_csv(file)
    
    # Clean column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace(r"[^a-zA-Z0-9_]", "", regex=True)
    )
    
    # Add name of the source table
    df["source_table"] = os.path.basename(file)
    
    final_list.append(df)

# Step 2: Stack all tables vertically
master = pd.concat(final_list, ignore_index=True)

# Step 3: Save final master dataset
master.to_csv("master_ir_dataset.csv", index=False)

print("Master dataset created successfully!")
