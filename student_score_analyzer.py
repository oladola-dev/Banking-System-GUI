def get_student_data():
    num_students = int(input("Enter number of students: "))
    student_scores = {}

    for _ in range(num_students):
        name = input("Enter student name: ")
        score = float(input(f"Enter score for {name}: "))
        student_scores[name] = score

    return student_scores

def calculate_average(scores):
    total = sum(scores.values())
    average = total / len(scores)
    return average

def find_top_student(scores):
    top_student = max(scores, key=scores.get)
    top_score = scores[top_student]
    return top_student, top_score

def main():
    print("📘 Student Score Analyzer")
    scores = get_student_data()

    average = calculate_average(scores)
    top_student, top_score = find_top_student(scores)

    print("\n📊 Results:")
    print(f"Average Score: {average:.2f}")
    print(f"Top Student: {top_student} with {top_score} points")

if __name__ == "__main__":
    main()