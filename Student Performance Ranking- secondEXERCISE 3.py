def calculate_average(scores_list):
    return sum(scores_list) / len(scores_list)


def get_grade(average):
    if average >= 90: return "A", "Excellent performance"
    elif average >= 80: return "B", "Very Good job"
    elif average >= 70: return "C", "Good effort"
    elif average >= 50: return "D", "Passable"
    else: return "F", "Needs significant improvement"


def rank_students(student_data):
    processed_students = []
    
    # Calculate values and unpack details
    for name, scores in student_data:
        avg = calculate_average(scores)
        grade, remark = get_grade(avg)
        processed_students.append((name, avg, grade))
        
    # Manual Bubble Sort algorithm (descending order by average score)
    n = len(processed_students)
    for i in range(n):
        for j in range(0, n - i - 1):
            if processed_students[j][1] < processed_students[j + 1][1]:
                # Swap entries
                processed_students[j], processed_students[j + 1] = processed_students[j + 1], processed_students[j]
                
    # Display the final ranked matrix table
    print(f"{'Rank':<6}{'Name':<15}{'Average':<10}{'Grade':<5}")
    print("-" * 36)
    for index, (name, avg, grade) in enumerate(processed_students, start=1):
        print(f"{index:<6}{name:<15}{avg:<10.2f}{grade:<5}")


# --- Execution ---
class_data = [
    ("Alice", [85, 92, 88, 91]),
    ("Bob", [70, 65, 72, 68]),
    ("Charlie", [95, 98, 92, 96]),
    ("Diana", [55, 60, 58, 62])
]

rank_students(class_data)