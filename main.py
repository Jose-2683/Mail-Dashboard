import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

# Read mail file
with open("Sample mails/mail1.txt", "r") as file:
    mail_content = file.read()

# Detect priority
urgent_keywords = ["urgent", "immediate", "asap", "deadline"]

priority = "Normal"

for word in urgent_keywords:
    if word.lower() in mail_content.lower():
        priority = "High"

# Detect authority
important_people = ["Director", "CEO", "Manager"]

authority = "Normal"

for person in important_people:
    if person.lower() in mail_content.lower():
        authority = "High"

# Data
data = {
    "Sender": ["Director TRIHMS"],
    "Subject": ["Revised BOQ Submission"],
    "Priority": [priority],
    "Authority Level": [authority]
}

# Create dataframe
df = pd.DataFrame(data)

# Save Excel
file_path = "Reports/daily_report.xlsx"
df.to_excel(file_path, index=False)

# Load workbook for formatting
workbook = load_workbook(file_path)
sheet = workbook.active

# Header formatting
header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")

for cell in sheet[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = header_fill

# Auto column width
for column in sheet.columns:
    max_length = 0
    column_letter = get_column_letter(column[0].column)

    for cell in column:
        try:
            if len(str(cell.value)) > max_length:
                max_length = len(str(cell.value))
        except:
            pass

    adjusted_width = max_length + 5
    sheet.column_dimensions[column_letter].width = adjusted_width

# Highlight high priority
for row in sheet.iter_rows(min_row=2):
    priority_cell = row[2]

    if priority_cell.value == "High":
        priority_cell.fill = PatternFill(
            start_color="FF0000",
            end_color="FF0000",
            fill_type="solid"
        )
        priority_cell.font = Font(color="FFFFFF", bold=True)

# Save formatted workbook
workbook.save(file_path)

print("Professional Excel report generated successfully!")