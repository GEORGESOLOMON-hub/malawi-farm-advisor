count = 0
urgent_cases = []

while True:
    name = input("What is your name? (type quit to exit)")

    if name == "quit":
        break
crop = input("What crop are you planting?")
rainfall = int(input("What is the rainfall in mm"))
temperature = int(input("What is the temperature in celsius"))
soil = input("Soil condition (dry/normal/waterlogged)?")

if rainfall < 20 and temperature > 32 and soil == "dry":
    advice = "CRITICAL - Irrigate immediatelly or crop will fail."
    urgent_cases.append(name)

elif rainfall < 20 and temperature > 32:
    advice = "URGENT - Drought stress. Irrigate soon"
    urgent_cases.append(name)
elif rainfall > 70 or soil == "waterlogged":
    advice = "WARNING - Excess water. Improve drainage."
elif 25 <= rainfall <= 60 and temperature <= 30:
    advice = "OPTIMAL - Perfect conditions. Apply fertilizer."
else:
    advice = "MONITOR - Check crop daily."

print("ADVICE FOR " + name + " " + advice)
print("---")
count += 1

print("SESSION COMPLETE")
print("Famers advised: " + str(count))
print("Urgent cases needing attention: " + str(urgent_cases))

file = open("session_report.txt", "a")
file.write("\n--- SESSION REPORT ---\n")
file.write("Farmers advised: " + str(count) + "\n")
file.write("Urgent cases: " + str(urgent_cases) + "\n")
file.write("----------------------\n")
file.close()

print("Report saved to session_report.txt")