from collection import school, enrollment

# Display original datasets
print("===== SCHOOL INFRASTRUCTURE DATA =====")
print(school.head())

print("\n===== ENROLLMENT DATA =====")
print(enrollment.head())
# Initial EDA
from initial_eda import perform_eda

perform_eda(school, "School Infrastructure")
perform_eda(enrollment, "Enrollment")

# Cleaning
from clean import school, enrollment

print("\n===== CLEANED SCHOOL DATA =====")
print(school.head())

print("\n===== CLEANED ENROLLMENT DATA =====")
print(enrollment.head())

print("\nColumns after cleaning:")
print(school.head())
print(enrollment.head())

# Merge datasets

from merge import merged_data

print("\n===== MERGED DATA =====")
print(merged_data.columns)

# Preprocess data for analysis

from process import preprocess_data

processed_data = preprocess_data(merged_data)

print("\n===== FINAL DATA =====")
print(processed_data.head())

processed_data.to_csv(
    "education_processed.csv",
    index=False
)

print("CSV Saved Successfully")

# Analytics

from analytics import lowest_enrollment

lowest_enrollment(
    processed_data,
    'Enroll_6_10',
    '6-10'
)

lowest_enrollment(
    processed_data,
    'Enroll_11_13',
    '11-13'
)

lowest_enrollment(
    processed_data,
    'Enroll_14_15',
    '14-15'
)

lowest_enrollment(
    processed_data,
    'Enroll_16_17',
    '16-17'
)

