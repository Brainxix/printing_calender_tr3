"""
imported the calendar module to display the calendar for a specific month and year.
 The user is prompted to enter the year and month (either as a number or full name).
  The program then uses the calendar.month() function to display the calendar for the specified month and year.
  
"""
import calendar

year = int(input("Enter the year: "))
month_input = input("Enter the month (number or full name): ")

months = {
    "january": 1,
    "february": 2,
    "march": 3,
    "april": 4,
    "may": 5,
    "june": 6,
    "july": 7,
    "august": 8,
    "september": 9,
    "october": 10,
    "november": 11,
    "december": 12
}

# Check if the user entered a number or a month name
if month_input.isdigit():
    month = int(month_input)
else:
    month = months[month_input.lower()]

print(calendar.month(year, month))