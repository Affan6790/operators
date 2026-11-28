field1=120
field2=85
field3=150
field4=95
field5=110

total = field1 + field2 + field3 + field4 + field5
average = total / 5

print("Total Harvest     :", total, "kg")
print("Average Per Field   :", average, "kg")


price_per_kg= 15
earnings= total * price_per_kg
print("Total Earning     : Rs.", earnings )


bags=total//25
leftover=total%25
print("Full Bags Packed     :", bags)
print("Leftover Grain     :", leftover ,"kg" )


last_year=500
print("Better then last year?      :", total > last_year)
print("Same as last year?      :", total == last_year)
print("At least as good?     :", total >= last_year)


total+=30
print("After Bonus Crop    :", total, "kg")
total-=15
print("After Seed Reserve    :", total, "kg")


bags=total // 25
print("Final bags Packed    :", bags)