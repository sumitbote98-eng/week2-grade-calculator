# Student Grade Calculator
# Name: Your Name
# Week 2 Project

def calculate_grade(avg):
    if avg >= 90:
        return 'A', 'Excellent!'
    elif avg >= 80:
        return 'B', 'Very Good!'
    elif avg >= 70:
        return 'C', 'Good'
    elif avg >= 60:
        return 'D', 'Need Improvement'
    else:
        return 'F', 'Failed'

def get_valid_marks(subject):
    while True:
        try:
            marks = float(input(f"{subject}: "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("Enter marks between 0 and 100")
        except:
            print("Invalid input! Enter number only")

def main():
    print("===== STUDENT GRADE CALCULATOR =====")

    while True:
        try:
            n = int(input("Enter number of students: "))
            if n > 0:
                break
        except:
            print("Enter valid number!")

    names = []
    results = []

    for i in range(n):
        print(f"\nStudent {i+1}")
        
        name = input("Enter name: ")
        names.append(name)

        m1 = get_valid_marks("Math")
        m2 = get_valid_marks("Science")
        m3 = get_valid_marks("English")

        avg = (m1 + m2 + m3) / 3
        grade, comment = calculate_grade(avg)

        results.append([avg, grade, comment])

    # Display
    print("\n===== RESULT =====")
    print("Name\tAvg\tGrade\tComment")

    for i in range(n):
        print(f"{names[i]}\t{results[i][0]:.1f}\t{results[i][1]}\t{results[i][2]}")

    # Statistics
    averages = [r[0] for r in results]

    print("\n===== STATISTICS =====")
    print("Class Avg:", sum(averages)/len(averages))
    print("Highest:", max(averages))
    print("Lowest:", min(averages))

if __name__ == "__main__":
    main()