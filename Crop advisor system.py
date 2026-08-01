# AI Crop Advisor System

print("====================================")
print("      AI CROP ADVISOR SYSTEM")
print("====================================")

soil = input("Enter Soil Type (Black/Red/Sandy/Clay): ").strip().lower()
season = input("Enter Season (Summer/Winter/Monsoon): ").strip().lower()

if soil == "black":
    if season == "monsoon":
        crop = "Cotton"
    elif season == "winter":
        crop = "Wheat"
    else:
        crop = "Sunflower"

elif soil == "red":
    if season == "monsoon":
        crop = "Groundnut"
    elif season == "winter":
        crop = "Millets"
    else:
        crop = "Pulses"

elif soil == "sandy":
    if season == "summer":
        crop = "Watermelon"
    elif season == "winter":
        crop = "Carrot"
    else:
        crop = "Groundnut"

elif soil == "clay":
    if season == "monsoon":
        crop = "Rice"
    elif season == "winter":
        crop = "Peas"
    else:
        crop = "Sugarcane"

else:
    crop = None

print("\n========== RESULT ==========")
if crop:
    print("Recommended Crop :", crop)
else:
    print("Invalid soil type entered.")
print("============================")
