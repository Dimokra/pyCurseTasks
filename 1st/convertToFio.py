def convertFIO():
    full_name = input("Enter FIO")
    full_name_separate = full_name.split()
    surname, name, patronymic = full_name_separate
    result = f"{surname[0].upper()}.{name[0].upper()}.{patronymic[0].upper()}"
    print(result)

convertFIO()