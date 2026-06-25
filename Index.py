#1 Types of Data in Python

rubix_cube_name = "GAN 11M pro"
cost = 50
quantity = 100
is_availabe = True

print ("Hello everyone ! I'm here to seel my rubix cubes !")
print ("I have 2 rubix's cubes. there name is", rubix_cube_name)
print ("It's cost is $", cost)
print ("There're ", quantity, "of them")
print ("Available? ", is_availabe)


print (type(rubix_cube_name))
print (type(cost))
print (type(quantity))
print (type(is_availabe))

#2 Arthematical Expressions (Of course in Python)

total = cost * quantity

print ("My cubes have total value of ", total)
print ("We have discount on my rubix cube of $10 !! means GAN 11M pro is of $", cost - 5)
print ("We have double stock for Moyu Ferroyoo v2 with same discount. Means, we have ", quantity * 2, "Ferroyoos !!!")

print ("FAQs :")

print ("Is price under $30 in discounts ??", cost < cost)
print ("Do we have stock of 300 ??", quantity < 300)
print ("")

# PART 4 — STRING OPERATIONS

shop_name = "Speed" + " " + "Cube" + " " + "Bites"

print("Shop name:", shop_name)

print("Letters in rubix cube name:", len(rubix_cube_name))

print("First letter of my Rubix cube(GAN 11M pro)", rubix_cube_name[0])

# PART 5 — SWAPPING VALUES

price_a = 50

price_b = 100

print("Before: $", price_a, "and $", price_b)

temp = price_a

price_a = price_b

price_b = temp

print("After:", price_a, "and", price_b)