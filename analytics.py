# analytics.py

# -----------------------------------
# Lowest Enrollment States
# -----------------------------------

def lowest_enrollment(df, column, age_group):

    print(f"\n===== LOWEST ENROLLMENT ({age_group}) =====")

    low = df.sort_values(
        by=column,
        ascending=True
    )[
        ['State_UT', column]
    ].head(10)

    print(low)