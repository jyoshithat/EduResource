from collection import school, enrollment

# Remove duplicate column
school = school.drop(columns=["Total Schools.1"])

# Remove India total row
school = school[school["India/State/UT"] != "India"]
enrollment = enrollment[enrollment["India/State/UT"] != "India"]
