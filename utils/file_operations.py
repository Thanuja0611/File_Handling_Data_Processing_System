import csv

def read_file(filename):
    try:
        with open(filename, mode="r", newline="") as file:
            reader = csv.DictReader(file)
            return list(reader)
    except FileNotFoundError:
        print("Error: File not found.")
        return []

def display_data(data):
    print("\nStudent Records")
    print("-" * 40)
    for row in data:
        print(row)

def filter_marks(data, minimum):
    filtered = []
    for row in data:
        if int(row["Marks"]) >= minimum:
            filtered.append(row)
    return filtered

def sort_marks(data):
    return sorted(data, key=lambda x: int(x["Marks"]), reverse=True)

def save_file(filename, data):
    if len(data) == 0:
        print("No data to save.")
        return

    with open(filename, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

def create_summary(filename, data):
    if len(data) == 0:
        print("No data available.")
        return

    total = len(data)
    average = sum(int(row["Marks"]) for row in data) / total

    with open(filename, mode="w") as file:
        file.write("Student Report\n")
        file.write("====================\n")
        file.write(f"Total Students: {total}\n")
        file.write(f"Average Marks: {average:.2f}\n")

