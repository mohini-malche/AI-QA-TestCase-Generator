from document_reader import read_docx
from generator import generate_testcases
import pandas as pd
import os
from datetime import datetime

requirements_folder = "../requirements"
output_folder = "../testcases"

for file_name in os.listdir(requirements_folder):

    if file_name.endswith(".docx"):
        print(f"Processing {file_name}")

        requirement = read_docx(
    os.path.join(
        requirements_folder,
        file_name
    )
)


        result = generate_testcases(requirement)

        rows = []

        for line in result.split("\n"):

            line = line.strip()

            if "|" in line:

                parts = line.split("|")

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

        excel_name = file_name.replace(
            ".txt",
            f"_{today}.xlsx"
        )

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

        print(f"{excel_name} generated")

print("All files processed successfully")