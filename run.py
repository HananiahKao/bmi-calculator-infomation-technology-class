from calculate import calculate_bmi

height_cm = int(input("Enter your height in cm:"))
weight = int(input("Enter your weight in kg:"))

bmi = calculate_bmi(height_cm/100, weight)
print(f"Your BMI value is {bmi}.")

print("Based on the Health Promotion Administration, Ministry of Health and Welfare, your BMI value is in the category of 「", end="")
if bmi < 18.5:
    print("體重過輕", end="")
elif bmi < 24:
    print("健康體位", end="")
elif bmi < 27:
    print("過重", end="")
elif bmi < 30:
    print("輕度肥胖", end="")
elif bmi < 35:
    print("中度肥胖", end="")
else:
    print("重度肥胖", end="")
print("」.")

