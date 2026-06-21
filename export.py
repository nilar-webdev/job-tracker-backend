from openpyxl import Workbook
from database import get_all_jobs

def create_excel_file():
    jobs= get_all_jobs()

    wb= Workbook()
    sheet= wb.active
    sheet.title= "Job Applications"

    #Header row
    headers =["Company" , "Role", "Status"," Applied Date","Notes"]
    sheet.append(headers)

    # One row per job
    for job in jobs:
        sheet.append([
            job["company"],
            job["role"],
            job["status"],
            job["applied_date"],
            job["notes"],
        ])

    file_path = "job_applications.xlsx"
    wb.save(file_path)
    return file_path





