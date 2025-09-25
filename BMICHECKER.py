height = float(input("enter your height in m"))
weight = float(input("enter your height in kg"))
BMI = weight / (height)**2
print("your BMI is", BMI) 
if bmi <= 18.4:
    print("you are underweight.")
elif BMI <= 24.9:
    print("you are healthy.")
elif BMI <= 29.9:
    print("you are overweight")
elif BMI <= 39.9:
    print("you are obese")
else:
    print("you are severely obese" ) 