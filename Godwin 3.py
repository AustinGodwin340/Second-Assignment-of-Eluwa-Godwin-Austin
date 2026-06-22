def calculate_average(scores_list):
    total = 0
    for score in scores_list:
        total = total + score
    average = total / len(scores_list)
    return average

def get_grade(average):
    if average >= 90:
        return "A — Excellent"
    elif average >= 80:
        return "B — Very Good"
    elif average >= 70:
        return "C — Good"
    elif average >= 60:
        return "D — Pass"
    else:
        return "F — Fail"

def rank_students(student_data):

    results = []
    for student in student_data:
        name  = student[0]
        scores = student[1]
        avg   = round(calculate_average(scores), 2)
        grade = get_grade(avg)
        results.append([name, avg, grade])

    n = len(results)
    for i in range(n):
        for j in range(0, n - i - 1):
            if results[j][1] < results[j + 1][1]:
                results[j], results[j + 1] = results[j + 1], results[j]

    print("=" * 55)
    print(f"{'Pos':<5} {'Name':<15} {'Average':<10} {'Grade'}")
    print("=" * 55)
    for position in range(len(results)):
        pos   = position + 1
        name  = results[position][0]
        avg   = results[position][1]
        grade = results[position][2]
        print(f"{pos:<5} {name:<15} {avg:<10} {grade}")
    print("=" * 55)

students = [
    ("Austin",   [85, 90, 78, 92]),
    ("Promise",     [60, 55, 70, 65]),
    ("Onye", [95, 88, 91, 97]),
    ("Chisom",   [73, 80, 68, 75]),
    ("Glory",     [50, 45, 55, 40]),
]
rank_students(students)