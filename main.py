from utils.file_operations import *

INPUT_FILE = "data/students.csv"
OUTPUT_FILE = "data/output.csv"
SUMMARY_FILE = "reports/summary.txt"

data = read_file(INPUT_FILE)

display_data(data)

filtered = filter_marks(data, 80)

sorted_data = sort_marks(filtered)

save_file(OUTPUT_FILE, sorted_data)

create_summary(SUMMARY_FILE, sorted_data)

print("\nProcessing Completed Successfully!")
print("Filtered data saved in data/output.csv")
print("Summary saved in reports/summary.txt")