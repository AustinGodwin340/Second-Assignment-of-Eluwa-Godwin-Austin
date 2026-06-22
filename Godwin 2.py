def analyze_age(dob_tuple):
    birth_day, birth_month, birth_year = dob_tuple
    
    current_day = 21
    current_month = 6
    current_year = 2026
    
    month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    
    if current_day < birth_day:
        current_month -= 1
        current_day += month_days[birth_month - 1]
        
    if current_month < birth_month:
        current_year -= 1
        current_month += 12
        
    days = current_day - birth_day
    months = current_month - birth_month
    years = current_year - birth_year
    
    if years < 0:
        stage = "Not yet born!"
    elif years <= 12:
        stage = "Child"
    elif years <= 19:
        stage = "Teenager"
    elif years <= 35:
        stage = "Young Adult"
    elif years <= 60:
        stage = "Adult"
    else:
        stage = "Senior"
        
    report = f"{years} Years, {months} Months, and {days} Days ({stage})"
    return report, years

def compare_ages(person_list):
    if not person_list:
        print("No family data provided!")
        return

    oldest_person = person_list[0][0]
    _, oldest_age = analyze_age(person_list[0][1])
    
    youngest_person = person_list[0][0]
    _, youngest_age = analyze_age(person_list[0][1])
    
    print("\n")
    
    for person in person_list:
        name = person[0]
        dob = person[1]
        
        report_string, age_years = analyze_age(dob)
        print(f"• {name:<10} : {report_string}")
        
        if age_years > oldest_age:
            oldest_age = age_years
            oldest_person = name
            
        if age_years < youngest_age:
            youngest_age = age_years
            youngest_person = name
            
    print(" ")
    print(f"Oldest Family Member: {oldest_person} ({oldest_age} years old)")
    print(f"Youngest Family Member: {youngest_person} ({youngest_age} years old)")
    print("\n")

family_members = [
    ("Grandpa Joe", (14, 8, 1952)),   
    ("Uncle Mark",  (28, 11, 1978)),  
    ("Sister Lily", (5, 3, 2010)),    
    ("Cousin Sam",  (19, 6, 2024)),   
    ("Me (Alex)",   (22, 6, 1998))    
]
compare_ages(family_members)