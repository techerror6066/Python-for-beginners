# To check given number is leaf year or not
year=int(input("Enter year:"))

if year%4==0 and(year % 100 !=0 or year % 400==0):
    print(f"Given year {year} is leap year")
else:
    print(f"Given year {year} isnot leap year.")
