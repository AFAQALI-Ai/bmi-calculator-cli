import time

# ===============================
# BMI FUNCTION
# ===============================
def BMI_calculator(weight_kg, height_cm):
    height_m = height_cm / 100
    return round(weight_kg / (height_m ** 2), 1)


# ===============================
# HEADER
# ===============================
print("\n" + "=" * 50)
print("        🧮 BMI CALCULATOR CLI")
print("=" * 50)


# ===============================
# OPTIONAL CONVERTER (NO BLOCKING FLOW)
# ===============================
print("\n🔄 UNIT CONVERTER (Optional)")
print("-" * 50)
print("="*30)
print("1. Feet/Inches → CM")
print("="*30)
print("="*30)
print("2. CM → Feet/Inches")
print("="*30)
print("="*30)
print("3. Skip Converter")
print("="*30)



choice = input("\nDo you want to use converter? (1/2/3): ")


height_cm_input = None
weight_kg_input = None


# ===============================
# HEIGHT CONVERSION
# ===============================
if choice == "1":
    feet = float(input("Feet: "))
    inches = float(input("Inches: "))
    height_cm_input = ((feet * 12) + inches) * 2.54
    print(f"✔ Height in CM: {round(height_cm_input, 2)}")

elif choice == "2":
    cm = float(input("Centimeters: "))
    total_inches = cm / 2.54
    ft = int(total_inches // 12)
    inch = round(total_inches % 12, 2)
    print(f"✔ Height: {ft} ft {inch} in")
    height_cm_input = cm

else:
    height_cm_input = float(input("\nHeight (cm): "))


# ===============================
# WEIGHT INPUT (SIMPLE)
# ===============================
weight_kg_input = float(input("\nWeight (kg): "))


# ===============================
# EXTRA INFO
# ===============================
age = int(input("Age: "))
gender = input("Gender (M/F): ")


# ===============================
# LOADING
# ===============================
print("\nCalculating", end="")
for _ in range(3):
    print(".", end="", flush=True)
    time.sleep(0.5)

print("\n")


# ===============================
# BMI CALCULATION
# ===============================
bmi = BMI_calculator(weight_kg_input, height_cm_input)


# ===============================
# CATEGORY
# ===============================
if bmi < 18.5:
    category = "Underweight"
elif bmi <= 24.9:
    category = "Normal"
elif bmi <= 29.9:
    category = "Overweight"
else:
    category = "Obese"


# ===============================
# OUTPUT
# ===============================
print("\n" + "=" * 50)
print("              📊 BMI REPORT")
print("=" * 50)

print(f"Age      : {age}")
print(f"Gender   : {gender}")
print(f"Height   : {round(height_cm_input, 2)} cm")
print(f"Weight   : {weight_kg_input} kg")

print("-" * 50)
print(f"Result   : {category}")
print(f"BMI      : {bmi} kg/m²")
print("=" * 50 + "\n")