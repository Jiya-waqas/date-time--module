import datetime
import calendar

current_time = datetime.datetime.now()
print("current time", current_time)

print (calendar.calendar(2023))

cal= calendar.TextCalendar(calendar.MONDAY)
print(cal.formatmonth(2023,8))