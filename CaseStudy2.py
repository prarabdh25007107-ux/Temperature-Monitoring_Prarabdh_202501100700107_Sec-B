import random
import time
min_limit = float(input("Enter minimum temperature limit: "))
max_limit = float(input("Enter maximum temperature limit: "))

print("\nTemperature Monitoring Started...\n")

while True:
    temperature = random.uniform(0, 100)

    print(f"Current Temperature: {temperature:.2f}°C")
    if temperature > max_limit:
        print("Alert: Temperature is too high")
    elif temperature < min_limit:
        print("Alert: Temperature is too low")
    else:
        print("Temperature is normal")

    print("-" * 40)

    time.sleep(2)