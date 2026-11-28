temperature = int(input("Enter today's temperature in Celsius: "))

if temperature < 20:
    outfit = "jacket"
    print("it is cold today")
    print("wear a", outfit)
else:
    outfit = "t-shirt"
    print("it is warm today")
    print("wear a", outfit)

is_raining = input("Is it raining today? (yes/no): ").lower()
if is_raining == "yes":
    print("Take an umbrella!")

wind_speed = int(input("Enter today's wind speed in km/h: "))
if wind_speed > 30:
    needs_windbreaker = "yes"
    print("It's windy today, ")
    print("you should wear a windbreaker.", needs_windbreaker)
else:
    needs_windbreaker = "no"
    print("It's not windy today.")
    print("wear a windbreaker.", needs_windbreaker)

print("=====WEATHER OUTFIT PICKER=====")
print("Temperature:", temperature)
print("outfit:", outfit)
print("raining:", is_raining)
print("=======================================")