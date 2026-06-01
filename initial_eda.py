from collection import school, enrollment

def perform_eda(data, name):

    print(f"\n===== {name} DATASET =====")

    print("\nFirst 5 rows:")
    print(data.head()   )

    print("\nShape:")
    print(data.shape)

    print("\nColumns:")
    print(data.columns)

    print("\nInfo:")
    data.info()

    print("\nMissing values:")
    print(data.isnull().sum())

    print("\nStatistics:")
    print(data.describe())

# Call function for School dataset
perform_eda(school, "School Infrastructure")

# Call function for Enrollment dataset
perform_eda(enrollment, "Age Enrollment")