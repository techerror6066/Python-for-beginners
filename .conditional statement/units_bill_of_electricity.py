# an electricity board charges accodring to following rates.
# for the first 20 units--------rs80
# for the next 80 units---------rs7.5 per unit
# for the next 100 units--------rs8.5 per unit
# for the beyond the 200 units---------rs9.5 per unit
# and add tax 15 % in total amount is charged ta all user.
unit=int(input("Enter total units:"))
if unit <=20:
    cost=80     # cost for 20 unit is fixed rs 80
elif unit <=100:
    cost=80+(unit-20)*7.5
elif unit <= 200:
    cost=80+80*7.5+(unit-100)*8.5
else:
    cost=80+80*7.5+100*8.5+(unit-200)*9.5
total_cost=1.15*cost # including 15% vat
print(f"Total cost without tax is Rs.{cost}")
print(f"Total cost of {unit} is Rs.{total_cost}")
    
