

#Logical operators: and (both conditions must be True) or (at least one condition must be True), not(negates the condition)

age = 18

if age >= 18:
    print("You can vote.")
else:
    print("You cannot vote yet.")


#Nested Conditionals

temperature = 32

if temperature > 30:
    print("It's a hot day, stay hydrated!")
elif  20 <= temperature <= 30:
    print("The weather is pleasant!")
else:
    print("Its a cold day, bundle up!")