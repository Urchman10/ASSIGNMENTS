# Full roster of 10 students
full_class = {"Chike", "Akor", "Oluchi", "Emenike", "Elvira", "Sochima", "Miracle", "James", "Benji", "Lucky"}

# Attendance for individual days
monday = {"Chike", "Oluchi", "Emenike", "Sochima", "James", "Lucky"}
tuesday = {"Chike", "Akor", "Emenike", "Elvira", "Sochima", "Benji"}
wednesday = {"Chike", "Oluchi", "Emenike", "Miracle", "James", "Benji"}

# 1. Attended all 3 days (Intersection of all sets)
attended_all_three = monday & tuesday & wednesday

# 2. Missed at least one day (Total class minus those who attended all three)
missed_at_least_one = full_class - attended_all_three

# 3. Never attended at all (Total class minus the union of all attendees)
all_attendees = monday | tuesday | wednesday
never_attended = full_class - all_attendees

# 4. Only came once
# Count how many times each student appeared using a dictionary loop
attendance_counts = {}
for student in all_attendees:
    count = (student in monday) + (student in tuesday) + (student in wednesday)
    attendance_counts[student] = count

only_came_once = {student for student, count in attendance_counts.items() if count == 1}

# --- Print Results ---
print(f"Attended all 3 days: {attended_all_three}")
print(f"Missed at least one day: {missed_at_least_one}")
print(f"Only came once: {only_came_once}")
print(f"Never attended at all: {never_attended}")