# date_text = input("Введите дату (ГГГГ-ММ-ДД): ")
date_text = "2026-12-15"
parts = date_text.split("-")
month_number = int(parts[1])
day = int(parts[2])
month_names = ["jan", "feb", "mar", "apr", "may", "jun",
               "jul", "aug", "sep", "oct", "nov", "dec"]
month_index = month_number - 1
month_name = month_names[month_index]
print(day, month_name)