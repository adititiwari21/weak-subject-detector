print("----- Student Performance Analyzer -----")

subjects = ["Math", "AI", "OS", "CN"]
marks = {}

for sub in subjects:
    score = int(input(f"Enter marks for {sub}: "))
    marks[sub] = score

weak = []
strong = []

for sub, score in marks.items():
    if score < 60:
        weak.append(sub)
    elif score >= 80:
        strong.append(sub)

average = sum(marks.values()) / len(marks)

print("\n--- Analysis Result ---")
print("Average Marks:", round(average, 2))
print("Weak Subjects:", weak if weak else "None")
print("Strong Subjects:", strong if strong else "None")

print("\n--- Suggestions ---")

if weak:
    print("Focus more on:", ", ".join(weak))
else:
    print("Great! No weak subjects.")