from datetime import date

date1 = date(2026, 12, 5)
date2 = date(2026, 12, 25)

difference = date2 - date1

print("Difference:", difference.days, "Days")
