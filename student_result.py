import json
import os

DATA_FILE = "students.json"


# ------------------ Utility ------------------
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


# ------------------ Core Features ------------------
def add_student():
    data = load_data()
    roll = input("Enter Roll Number: ").strip()

    if roll in data:
        print("❌ Student already exists!")
        return

    name = input("Enter Student Name: ").strip()
    subjects = {}

    n = int(input("Enter number of subjects: "))
    for _ in range(n):
        sub = input("Subject Name: ").strip()
        marks = float(input(f"Marks in {sub} (out of 100): "))
        subjects[sub] = marks

    data[roll] = {"name": name, "subjects": subjects}
    save_data(data)
    print(f"✅ Student {name} added successfully!")


def calculate_gpa(marks_dict):
    total = sum(marks_dict.values())
    avg = total / len(marks_dict)
    gpa = (avg / 10)  # GPA on scale of 10
    return round(gpa, 2)


def show_report():
    data = load_data()
    if not data:
        print("⚠ No student records found!")
        return

    print("\n📊 Student Reports")
    print("=" * 40)

    rank_list = []
    subject_performance = {}

    for roll, info in data.items():
        gpa = calculate_gpa(info["subjects"])
        cgpa = gpa  # since single semester demo
        rank_list.append((info["name"], cgpa))

        print(f"\n👤 {info['name']} (Roll: {roll})")
        for sub, marks in info["subjects"].items():
            print(f"   {sub}: {marks}")
            subject_performance.setdefault(sub, []).append(marks)
        print(f"   GPA/CGPA: {cgpa}\n")

    # Rank List
    print("\n🏆 Rank List:")
    rank_list.sort(key=lambda x: x[1], reverse=True)
    for i, (name, cgpa) in enumerate(rank_list, 1):
        print(f" {i}. {name} -> CGPA: {cgpa}")

    # Topper
    topper = rank_list[0]
    print(f"\n🥇 Topper: {topper[0]} with CGPA {topper[1]}")

    # Subject-wise performance
    print("\n📚 Subject-wise Average Performance:")
    for sub, marks in subject_performance.items():
        avg = sum(marks) / len(marks)
        print(f" {sub}: {round(avg, 2)}")


# ------------------ Menu ------------------
def main():
    while True:
        print("\n===== Student Result Management =====")
        print("1. Add Student")
        print("2. Show Reports")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            show_report()
        elif choice == "3":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
