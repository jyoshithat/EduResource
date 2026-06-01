import pandas as pd
from clean import school, enrollment

# Merge datasets using common column
merged_data = pd.merge(
    school,
    enrollment,
    on="India/State/UT"
)

# Remove duplicate serial number column
merged_data.drop(columns=["Sl. No._y"], inplace=True)

# Rename remaining serial number column
merged_data.rename(
    columns={"Sl. No._x": "Sl. No."},
    inplace=True
)