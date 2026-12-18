import pandas as pd
from pathlib import Path

# Folder where this Python script is located
folder = Path(__file__).resolve().parent

# Input and output
input_file = folder / "bacData_new2.csv"
output_file = folder / "bacData_unique.csv"

print("Looking for:")
print(input_file)

# Check that the file exists
if not input_file.exists():
    print("ERROR: File not found!")
    print(input_file)
    input("Press Enter to exit...")
    exit()

# Read CSV
df = pd.read_csv(input_file)

# Remove duplicate airlines while keeping their original order
def make_unique(value):
    if pd.isna(value):
        return value

    airlines = str(value).split("/")

    unique_airlines = []
    seen = set()

    for airline in airlines:
        airline = airline.strip()

        if airline and airline not in seen:
            unique_airlines.append(airline)
            seen.add(airline)

    return "/".join(unique_airlines)


# Apply to Airline column
df["Airline"] = df["Airline"].apply(make_unique)

# Save
df.to_csv(output_file, index=False)

print()
print("DONE!")
print(f"Saved to: {output_file}")
input("Press Enter to exit...")