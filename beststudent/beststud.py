students = {
    "Alice": [85, 92, 78, 96],
    "Bob": [70, 65, 80, 72],
    "Charlie": [90, 88, 94, 91],
    "Diana": [60, 75, 68, 82],
    "Eve": [95, 89, 84, 90],
    "Frank": [77, 81, 79, 85],
}


def get_top_students(students: dict, n: int) -> list:
    averages = [(name, sum(grades) / len(grades)) for name, grades in students.items()]
    averages = sorted(averages, key=lambda student: student[1], reverse=True)
    return averages[:n]


top = get_top_students(students, 3)

for i, (name, avg) in enumerate(top, start=1):
    print(f"{i}. {name} — {avg} баллов")