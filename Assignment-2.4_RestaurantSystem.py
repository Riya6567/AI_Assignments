# Fuzzy Restaurant Rating System (Simple & Easy)

def fuzzify_service(value):
    if value <= 3:
        return {'poor': 1, 'average': 0, 'good': 0}
    elif 3 < value <= 6:
        return {'poor': (6 - value)/3, 'average': (value - 3)/3, 'good': 0}
    elif 6 < value <= 8:
        return {'poor': 0, 'average': (8 - value)/2, 'good': (value - 6)/2}
    else:
        return {'poor': 0, 'average': 0, 'good': 1}

def fuzzify_ambience(value):
    if value <= 3:
        return {'bad': 1, 'average': 0, 'excellent': 0}
    elif 3 < value <= 6:
        return {'bad': (6 - value)/3, 'average': (value - 3)/3, 'excellent': 0}
    elif 6 < value <= 8:
        return {'bad': 0, 'average': (8 - value)/2, 'excellent': (value - 6)/2}
    else:
        return {'bad': 0, 'average': 0, 'excellent': 1}

def fuzzify_cost(value):
    if value <= 3:
        return {'cheap': 1, 'moderate': 0, 'expensive': 0}
    elif 3 < value <= 6:
        return {'cheap': (6 - value)/3, 'moderate': (value - 3)/3, 'expensive': 0}
    elif 6 < value <= 8:
        return {'cheap': 0, 'moderate': (8 - value)/2, 'expensive': (value - 6)/2}
    else:
        return {'cheap': 0, 'moderate': 0, 'expensive': 1}

# Defuzzification (crisp output)
def defuzzify(rules):
    num = 0
    den = 0
    for rating, degree in rules:
        num += rating * degree
        den += degree
    return num / den if den != 0 else 0

# Fuzzy Inference Rules
def fuzzy_inference(service, ambience, cost):
    rules = []
    s = fuzzify_service(service)
    a = fuzzify_ambience(ambience)
    c = fuzzify_cost(cost)

    # Simple rule base
    rules.append((9, min(s['good'], a['excellent'], c['cheap'])))       # Excellent overall
    rules.append((7, min(s['good'], a['average'], c['moderate'])))      # Good service & ambience
    rules.append((5, min(s['average'], a['average'], c['moderate'])))   # Average all
    rules.append((3, min(s['poor'], a['bad'], c['expensive'])))         # Poor overall
    rules.append((4, min(s['average'], a['bad'], c['cheap'])))          # Ambience poor but cheap
    rules.append((8, min(s['good'], a['excellent'], c['moderate'])))    # Good ambience

    rating = defuzzify(rules)
    return rating

# -----------------------------
# User Input
# -----------------------------
service = float(input("Enter Service (0-10): "))
ambience = float(input("Enter Ambience (0-10): "))
cost = float(input("Enter Cost (0-10): "))

# Compute Fuzzy Rating
final_rating = fuzzy_inference(service, ambience, cost)

print(f"\nFuzzy Restaurant Rating: {final_rating:.2f} / 10")

if final_rating >= 8:
    print(" Excellent Restaurant!")
elif final_rating >= 5:
    print(" Good Restaurant.")
else:
    print(" Needs Improvement.")
