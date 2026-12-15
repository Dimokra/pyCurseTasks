from datetime import datetime

def days_from_year_start(date_str):
    date = datetime.strptime(date_str, "%Y-%m-%d")
    day_number = date.timetuple().tm_yday
    return day_number
user_input = "2020-01-05"
user_input2 = "2026-11-18"
print(f">>{days_from_year_start(user_input)}")
print(f">>{days_from_year_start(user_input2)}")