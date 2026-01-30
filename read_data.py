import openpyxl
import os

def get_absolute_path(relative_path):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    os.path.abspath(base_dir, relative_path)

def get_credentials(statusfilter, file_path, sheet_name):
    absolute_path = get_absolute_path(filepath)

    if not os.path.exists(absolute_path):
        raise FileNotFoundError(f"Excal not found in the path {absolute_path}")

    workbook = openpyxl.load_workbook(absolute_path)
    sheet = workbook[sheet_name]

    credentials = []

    for row in range(2, sheet.max_row + 1):
        username = sheet.cell(row=row, column=1).value
        password = sheet.cell(row=row, column=2).value
        status = sheet.cell(row=row, column=3).value

        if status == statusfilter:
            credentials.append((username, password))
    return credentials

def get_valid_credentials():
    return get_credentials(
        statusfilter = "Valid",
        file_path = "testdata/credentials.xlsx",
        sheet_name = "test_data"
    )

def get_invalid_credentials():
    return get_credentials(
        statusfilter="Invalid",
        file_path = "testdata/credentials.xlsx",
        sheet_name = "test_data"
    )