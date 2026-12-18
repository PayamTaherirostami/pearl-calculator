import pandas as pd
from pathlib import Path

# Get the folder where this Python script is located
folder = Path(__file__).resolve().parent

# Input CSV file
input_file = folder / "bacData_new.csv"

# Output CSV file
output_file = folder / "bacData_new2.csv"

# Read CSV
df = pd.read_csv(input_file)

# Group by BAC and combine Airline values
result = (
    df.groupby("BAC", as_index=False)["Airline"]
    .agg(lambda x: "/".join(x.dropna().astype(str).unique()))
)

# Save the new CSV
result.to_csv(output_file, index=False)

print("Done!")
print(f"New file saved to: {output_file}")

# Display result
print(result)