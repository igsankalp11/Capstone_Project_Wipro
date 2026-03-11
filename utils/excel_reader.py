from openpyxl import load_workbook

def read_booking_data(file_path):

    workbook = load_workbook(file_path)
    sheet = workbook.active

    data = []

    headers = [cell.value for cell in sheet[1]]

    for row in sheet.iter_rows(min_row=2, values_only=True):
        record = dict(zip(headers, row))
        data.append(record)

    return data