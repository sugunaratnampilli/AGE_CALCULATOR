from datetime import date

day=int(input("Enter Your birthday: "))
month=int(input("Enter your birthday month: "))
year=int(input("Enter your birthday year: "))
birthdate=date(year,month,day)
print(f"\nBirthday date:{birthdate}")
today = date.today()
print(f"\nToday date:{today}")
year_=today.year- birthdate.year
month_=today.month-birthdate.month
day_=today.day-birthdate.day
if (today.month)<(birthdate.month):
    year_-=1
print("\n+=========================================================+")
print("|     Your Age is ",year_,"years ,",month_,"months , and ",day_,"days     |")
print("+=========================================================+")
