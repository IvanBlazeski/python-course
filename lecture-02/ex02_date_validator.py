date = input("Date (DD.MM.YYYY): ")
parts = date.split(".")
day = int(parts[0])
month = int(parts[1])
year = int(parts[2])

is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

days_in_month = [31, 29 if is_leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
month_names = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]

if not (1 <= month <= 12):
    print(f"{date} -> invalid: month must be 1-12")
else:
    max_day = days_in_month[month - 1]
    name = month_names[month - 1]
    if month == 2 and day == 29 and not is_leap:
        print(f"{date} -> invalid: {year} is not a leap year")
    elif not (1 <= day <= max_day):
        print(f"{date} -> invalid: {name} has {max_day} days")
    else:
        day_of_year = sum(days_in_month[:month - 1]) + day
        print(f"{date} -> valid, day {day_of_year} of {year}")