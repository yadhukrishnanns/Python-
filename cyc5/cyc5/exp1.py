import calendar
year = int(input("Enter the year to check if leap year or not: "))
if(calendar.isleap(year)):
	print(f"{year} is leap year")
else:
	print(f"{year} is not a leap year")
