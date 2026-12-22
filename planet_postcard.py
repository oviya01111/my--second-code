import random

planets = ["Mango Moon", "Cloudberry-9", "The Quiet Planet", "Jellybean World"]
creatures = ["a tiny dragon who collects buttons", "a robot poet", "a sleepy moon rabbit", "a friendly cloud with glasses"]
weather = ["rain made of glitter", "warm snowflakes", "gentle purple winds", "bubbles drifting through the sky"]
missions = ["find the planet's missing song", "deliver a cookie to the moon", "teach the robots how to dance", "map a forest that moves at night"]

planet = random.choice(planets)
creature = random.choice(creatures)
forecast = random.choice(weather)
mission = random.choice(missions)

print("📮 LOST PLANET POSTCARD")
print(f"\nGreetings from {planet}!")
print(f"Today's weather: {forecast}.")
print(f"I met {creature}.")
print(f"Our mission: {mission}.")
print("\nWish you were here! 🌠")
