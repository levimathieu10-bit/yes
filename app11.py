height=float (input("What is your height in cm: "))
weight=float (input("What is your weight in kg: "))

BMI= weight/(height/100)**2

print("Your BMI is", round(BMI, 2))

if BMI <= 18.4:
    print("You are under the weight you should be. No!!!")
elif BMI<=24.9:
    print("YEAH! You are the heathiest person alive.")
elif BMI<=29.9:
    print("Nope! You are overweight.")
elif BMI<=39.9:
    print("DUDE!! You are concerningly overweight.")
else:
    print("AHHHHHH! Go to the doctor NOW! You are obese")