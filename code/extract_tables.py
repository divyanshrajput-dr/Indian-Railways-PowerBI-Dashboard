import docx
import pandas as pd

# Load the uploaded document
file_path = "C:/Users/anshr/Downloads/IR Year Book 2023-24-English_dataset.docx"
doc = docx.Document(file_path)

necessary_keywords = [
    "Key Statistics",
    "Passengers Originating",
    "Passenger Kilometres",
    "Tonnes originating",
    "Freight Traffic",
    "Number of Locomotives",
    "Rolling stock",
    "Electrification",
    "Track renewals",
    "Revenue",
    "Expenses",
    "Net Revenue",
    "Financial Results"
]

selected_tables = []
table_count = 0

for table in doc.tables:
    table_text = " ".join([cell.text for row in table.rows for cell in row.cells])

    # Check if the table contains any necessary keyword
    if any(keyword.lower() in table_text.lower() for keyword in necessary_keywords):

        df = pd.DataFrame([[cell.text for cell in row.cells] for row in table.rows])

        # Clean table header
        df.columns = df.iloc[0]
        df = df[1:].reset_index(drop=True)

        table_count += 1
        df.to_csv(f"necessary_table_{table_count}.csv", index=False)
        selected_tables.append(df)

print(f"Extracted {table_count} necessary tables.")
