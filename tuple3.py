from datetime import date
date1=(19,12,2026)
date2=(29,12,2026)
d1=date(date1[2],date1[1],date1[0])
d2=date(date2[2],date2[1],date2[0])
day=abs((d2-d1).days)

print("Date1:",date1)
print("Date2:",date2)
print("Number of days:",day)
