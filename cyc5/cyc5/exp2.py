import datetime

now = datetime.datetime.now()

print(now)
print("a) Current date and time: ", now.strftime("%Y-%m-%d %H:%M:%S"))
print("b) Current Year:", now.strftime("%Y"))
print("c) Month of the year:", now.strftime("%B"))
print("d) Week number of the year:", now.strftime("%U"))
print("e) Weekday of the week (0=Sunday):", now.strftime("%w"))
print("f) Day of year:", now.strftime("%j"))
print("g) Day of the month:", now.strftime("%d"))
print("h) Day of week:", now.strftime("%A"))
