def fuzzify_dirtiness(dirtiness):
    if dirtiness <= 5:
        return {'low': 1 - dirtiness / 5, 'high': dirtiness / 5}
    else:
        return {'low': 0, 'high': 1}
def fuzzify_load(load):
    if load <= 5:
        return {'small': 1 - load / 5, 'large': load / 5}
    else:
        return {'small': 0, 'large': 1}
def washing_time(dirtiness_level, load_level):
    # Rules
    short = min(dirtiness_level['low'], load_level['small'])  # low dirt & small load
    long = min(dirtiness_level['high'], load_level['large'])  # high dirt & large load

    # Combine outputs
    result = short * 30 + long * 60  # short = 30 min, long = 60 min
    weight = short + long
    if weight == 0:
        return 30  # default
    return result / weight

# Example
dirtiness_input = int(input("Enter dirtiness (0-10): "))   # 0-10
load_input = int(input("Enter load (0-10): "))        # 0-10

dirt_level = fuzzify_dirtiness(dirtiness_input)
load_level = fuzzify_load(load_input)

time = washing_time(dirt_level, load_level)
print(f"Recommended washing time: {time:.2f} minutes")