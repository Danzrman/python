# Student Name: Your Name Here
# Date: 3 August 2025
# Assignment Title: ICT701 Programming Fundamentals - Branch Feedback Analysis

import os
import re

# ============ TASK 1 ============ #

def calculate_weighted_score(feedback, staff, availability, overall):
    """
    Calculates the total weighted satisfaction score.
    """
    return (feedback * 0.25) + (staff * 0.30) + (availability * 0.20) + (overall * 0.25)

def process_branch_file(filename):
    """
    Processes a single branch file and returns:
    - average scores for each category
    - list of low satisfaction customer IDs
    """
    feedback_scores = []
    staff_scores = []
    availability_scores = []
    overall_scores = []
    low_satisfaction_customers = []

    with open(filename, 'r') as file:
        for line_num, line in enumerate(file, start=1):
            parts = line.strip().split()
            if len(parts) != 5:
                print(f"Skipping invalid line {line_num} in {filename}")
                continue
            try:
                fb, staff, avail, overall = map(float, parts[:4])
                cust_id = parts[4]
            except ValueError:
                print(f"Invalid data format in line {line_num} of {filename}")
                continue

            feedback_scores.append(fb)
            staff_scores.append(staff)
            availability_scores.append(avail)
            overall_scores.append(overall)

            total_score = calculate_weighted_score(fb, staff, avail, overall)
            if total_score < 60:
                low_satisfaction_customers.append(cust_id)

    count = len(feedback_scores)
    if count == 0:
        return None

    avg_feedback = sum(feedback_scores) / count
    avg_staff = sum(staff_scores) / count
    avg_availability = sum(availability_scores) / count
    avg_overall = sum(overall_scores) / count

    return {
        "avg_feedback": round(avg_feedback, 2),
        "avg_staff": round(avg_staff, 2),
        "avg_availability": round(avg_availability, 2),
        "avg_overall": round(avg_overall, 2),
        "low_satisfaction_customers": low_satisfaction_customers
    }

def write_avg_file(branch_code, data):
    """
    Writes average scores to 'BRANCH_CODE_avg.txt'
    """
    with open(f"{branch_code}_avg.txt", 'w') as file:
        file.write(f"Branch Code: {branch_code}\n")
        file.write(f"Average Feedback Score: {data['avg_feedback']}\n")
        file.write(f"Average Staff Courtesy Score: {data['avg_staff']}\n")
        file.write(f"Average Product Availability: {data['avg_availability']}\n")
        file.write(f"Average Overall Satisfaction: {data['avg_overall']}\n")

def write_low_satisfaction_file(branch_code, customer_ids):
    """
    Writes low satisfaction customer IDs to 'BRANCH_CODE_low_satisfaction.txt'
    """
    with open(f"{branch_code}_low_satisfaction.txt", 'w') as file:
        file.write("Customers below satisfaction threshold (score < 60):\n")
        for cid in customer_ids:
            file.write(cid + "\n")


def run_task1():
    """
    Runs Task 1: Processes only valid branch files in the current directory.
    """
    print("Running Task 1: Branch File Processing")
    branch_files = [f for f in os.listdir() if re.fullmatch(r"BR\d{3}\.txt", f)]

    if not branch_files:
        print("No valid branch files found.")
        return

    for filename in branch_files:
        branch_code = filename.replace(".txt", "")
        print(f"Processing {filename}...")
        result = process_branch_file(filename)
        if result:
            write_avg_file(branch_code, result)
            write_low_satisfaction_file(branch_code, result["low_satisfaction_customers"])
        else:
            print(f"Skipped {filename} due to invalid or empty data.")


# ============ TASK 2 ============ #

def read_report_file(filename):
    """
    Reads the customer_feedback_report.txt file into a list of lines.
    """
    try:
        with open(filename, 'r') as file:
            lines = file.readlines()
        return lines
    except FileNotFoundError:
        print("Report file not found.")
        return []

def keyword_search(lines):
    """
    Continuously prompts user to search for keywords (case-insensitive).
    """
    print("\nRunning Task 2: Keyword Search")
    while True:
        keyword = input("Enter keyword to search (or 'exit' to quit): ").strip()
        if keyword.lower() == "exit":
            print("Exiting keyword search.")
            break

        count = sum(line.lower().count(keyword.lower()) for line in lines)
        print(f"'{keyword}' found {count} time(s) in the report.\n")

def run_task2():
    """
    Runs Task 2 by reading the report and enabling keyword search.
    """
    report_lines = read_report_file("customer_feedback_report.txt")
    if report_lines:
        keyword_search(report_lines)


# ============ MAIN ============ #

if __name__ == "__main__":
    run_task1()
    run_task2()
