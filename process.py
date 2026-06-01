# process.py

def preprocess_data(df):

    # -----------------------------------
    # Rename columns
    # -----------------------------------

    df = df.rename(columns={

        'India/State/UT':'State_UT',

        'Functional Computer Facility for Pedagogical Purposes':'Computer',

        'Internet Facility':'Internet',

        'Functional Electricity':'Electricity',

        'Functional Drinking Water':'Water',

        "Functional Girls' Toilet":"Girls_Toilet",

        "Functional Boys' Toilet":"Boys_Toilet",

        'Age-Specific Enrolment Rate (ASER) - Age 6-10 years - Total':'Enroll_6_10',

        'Age-Specific Enrolment Rate (ASER) - Age 11-13 years - Total':'Enroll_11_13',

        'Age-Specific Enrolment Rate (ASER) - Age 6-13 years - Total':'Enroll_6_13',

        'Age-Specific Enrolment Rate (ASER) - Age 14-15 years - Total':'Enroll_14_15',

        'Age-Specific Enrolment Rate (ASER) - Age 16-17 years - Total':'Enroll_16_17'

    })


    # -----------------------------------
    # Infrastructure percentages
    # -----------------------------------

    df['Internet_Percentage'] = (
        df['Internet']
        /
        df['Total Schools']
    ) * 100


    df['Computer_Percentage'] = (
        df['Computer']
        /
        df['Total Schools']
    ) * 100


    df['Electricity_Percentage'] = (
        df['Electricity']
        /
        df['Total Schools']
    ) * 100


    df['Water_Percentage'] = (
        df['Water']
        /
        df['Total Schools']
    ) * 100


    df['Girls_Toilet_Percentage'] = (
        df['Girls_Toilet']
        /
        df['Total Schools']
    ) * 100


    df['Boys_Toilet_Percentage'] = (
        df['Boys_Toilet']
        /
        df['Total Schools']
    ) * 100


    # -----------------------------------
    # Enrollment dropout metrics
    # -----------------------------------

    df['Drop_6_10_to_11_13'] = (

        df['Enroll_6_10']

        -

        df['Enroll_11_13']

    )


    df['Drop_11_13_to_14_15'] = (

        df['Enroll_11_13']

        -

        df['Enroll_14_15']

    )


    df['Drop_14_15_to_16_17'] = (

        df['Enroll_14_15']

        -

        df['Enroll_16_17']

    )


    # -----------------------------------
    # Digital infrastructure score
    # -----------------------------------

    df['Digital_Score'] = (

        df['Internet_Percentage']

        +

        df['Computer_Percentage']

    ) / 2


    # -----------------------------------
    # Basic infrastructure score
    # -----------------------------------

    df['Basic_Infra_Score'] = (

        df['Electricity_Percentage']

        +

        df['Water_Percentage']

        +

        df['Girls_Toilet_Percentage']

        
        +
        df['Boys_Toilet_Percentage']

    ) / 4


    # -----------------------------------
    # Round values
    # -----------------------------------

    percentage_columns = [

        'Internet_Percentage',

        'Computer_Percentage',

        'Electricity_Percentage',

        'Water_Percentage',

        'Girls_Toilet_Percentage',

        'Boys_Toilet_Percentage',

        'Digital_Score',

        'Basic_Infra_Score'

    ]


    for col in percentage_columns:

        df[col] = df[col].round(2)


    return df