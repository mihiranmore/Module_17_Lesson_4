field_1 = 9
field_2 = 13
field_3 = 16
field_4 = 18
field_5 = 23

total = field_1 + field_2 + field_3 + field_4 + field_5
average = total / 5

print("Field 1 grains : ", field_1,"Kilogram" ,"\n")
print("Field 2 grains : ", field_2,"Kilogram", "\n")
print("Field 3 grains : ", field_3,"Kilogram", "\n")
print("Field 4 grains : ", field_4,"Kilogram", "\n")
print("Field 5 grains : ", field_5,"Kilogram", "\n")

print("Total grains of all five fields are : ",total,"Kilogram","\n")
print("Average of grains of all five fields are : ",average,"Kilogram","\n")

price_per_Kg = 15
our_selling_price = total * price_per_Kg

print("Price per Kg : ",price_per_Kg,"rupees \n")
print("Total earning will be : ",our_selling_price,"rupees \n")

bags_needed = total // 25
left_over = total % 25

print("Bags needed are : ",bags_needed,"\n")
print("Left Over grains are : ",left_over,"Kilograms","\n")

last_year = 70

print("Last year grains were : ",last_year,"\n")
print("Better than last year? : ", total < last_year,"\n")
print("Same as the last year? : ",total == last_year,"\n")
print("At least better than last year? :",total >= last_year,"\n")

total += 30
print("After the bonus crop : ",total,"Kilograms \n")

total -= 15
print("After saving the seeds for the next year : ",total,"Kilograms \n")

bags_needed_after = total // 25
print("Then bags needed are : ",bags_needed_after,"\n")