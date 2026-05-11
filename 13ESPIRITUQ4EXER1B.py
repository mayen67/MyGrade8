#EXER1B

print("""When is your birthday?
 """)

months={
    1:"January",
    2:"February",
    3:"March",
    4:"April",
    5:"May",
    6:"June",
    7:"July",
    8:"August",
    9:"September",
    10:"October",
    11:"November",
    12:"December"
    }

year=float(input("Please enter the year: "))
leap_check=year%4 #leap year check
if leap_check==0:
    leap="TRUE"
year=int(year+0)

#error checking
month=int(input("Please enter the month (numerical): "))
while not month<=12 or not month>=1:
    month=int(input("Invalid input. Please enter the month (numerical): "))

day=int(input("Please enter the day (numerical): "))
while month==2 and ((day<29 and leap=="TRUE") or (day==29 and leap!="TRUE")):
    day=int(input("Invalid input. Please enter the day (numerical): "))
while day>30 and (month==4 or month==6 or month==9 or month==11):
    day=int(input("Invalid input. Please enter the day (numerical): "))

#weekday suffering
import datetime
w=datetime.date(year, month, day)


#outputs
print("""
Output""")
print(f"{month}/{day}/{year}")
print(months[month])
print(w.strftime("%A"))
input("""
Happy birthday, even if advanced or belated, because everyone deserves at least a happy day a year!""")
