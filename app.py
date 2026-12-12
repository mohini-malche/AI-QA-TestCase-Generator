from document_reader import read_docx
from generator import generate_testcases

import pandas as pd
import os

from datetime import datetime

from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment


requirements_folder = "../requirements"
output_folder = "../testcases"

os.makedirs(output_folder, exist_ok=True)


for file_name in os.listdir(requirements_folder):

    if not file_name.endswith(".docx"):
        continue

    print(f"Processing {file_name}")

    file_path = os.path.join(
        requirements_folder,
        file_name
    )

    requirement = read_docx(file_path)

    result = generate_testcases(requirement)

    rows = []

    for line in result.split("\n"):

        line = line.strip()

        if "|" in line:

            parts = [p.strip() for p in line.split("|")]

            if len(parts) == 8:
                rows.append(parts)

    df = pd.DataFrame(
        rows,
        columns=[
            "TC_ID",
            "Scenario",
            "Precondition",
            "Steps",
            "Expected_Result",
            "Type",
            "Priority",
            "Automation"
        ]
    )

    today = datetime.now().strftime("%Y-%m-%d")

    base_name = os.path.splitext(file_name)[0]

    output_file = os.path.join(
        output_folder,
        f"{base_name}_TC_{today}.xlsx"
    )

    df.to_excel(
        output_file,
        index=False,
        engine="openpyxl"
    )

    # ==========================
    # Excel Formatting
    # ==========================

    wb = load_workbook(output_file)
    ws = wb.active

    header_fill = PatternFill(
        fill_type="solid",
        start_color="1F4E78",
        end_color="1F4E78"
    )

    header_font = Font(
        bold=True,
        color="FFFFFF"
    )

    # Format Header
    for cell in ws[1]:
     cell.fill = header_fill
    cell.font = header_font 

    # Wrap Text
    for row in ws.iter_rows():
        for cell in row:
            cell.alignment = Alignment(
                wrap_text=True,
                vertical="top"
            )

    # Auto Width
    for column in ws.columns:

        max_length = 0
        column_letter = column[0].column_letter

        for cell in column:

            try:
                if cell.value:
                    max_length = max(
                        max_length,
                        len(str(cell.value))
                    )

            except Exception:
                pass

        adjusted_width = min(max_length + 5, 50)

        ws.column_dimensions[
            column_letter
        ].width = adjusted_width

    wb.save(output_file)

    print(f"Generated: {output_file}")

print("All files processed successfully")