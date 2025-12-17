# Simple Fuzzy Logic Based Temperature Controller
def fuzzy_temperature(temp):
    # Fuzzification
    if temp <= 10:
        low = 1
    elif 10 < temp < 30:
        low = (30 - temp) / 10
    else:
        low = 0

    if 20 < temp < 30:
        medium = (temp - 20) / 10
    elif 30 <= temp <= 40:
        medium = (40 - temp) / 10
    else:
        medium = 0

    if temp <= 30:
        high = 0
    elif 30 < temp < 40:
        high = (temp - 30) / 10
    else:
        high = 1

    return low, medium, high


def defuzzify(low, medium, high):
    # Rule Base (Fan speed in percentage)
    # Low -> 30%, Medium -> 60%, High -> 90%
    fan_speed = (low * 30 + medium * 60 + high * 90) / (low + medium + high)
    return fan_speed

# ---- Main Program ----
temperature = float(input("Enter current temperature (°C): "))

# Fuzzification
low, medium, high = fuzzy_temperature(temperature)

# Defuzzification
if (low + medium + high) != 0:
    fan_speed = defuzzify(low, medium, high)
else:
    fan_speed = 0

print("\nFuzzy Membership Values:")
print(f"Low: {low:.2f}, Medium: {medium:.2f}, High: {high:.2f}")

print(f"\nCalculated Fan Speed: {fan_speed:.2f}%")
