import random

# 1. Generate a random integer between 1 and 10 (inclusive)
rand_int = random.randint(1, 10)
print(f"Random integer: {rand_int}")

# 2. Generate a random float between 0.0 and 1.0
rand_float = random.random()
print(f"Random float: {rand_float}")

# 3. Pick a random item from a list
colors = ["red", "blue", "green", "yellow"]
chosen_color = random.choice(colors)
print(f"Chosen color: {chosen_color}")

# 4. Shuffle a list in place
cards = [1, 2, 3, 4, 5]
random.shuffle(cards)
print(f"Shuffled list: {cards}")

# 5. Pick multiple unique items from a list (without replacement)
winners = random.sample(colors, k=2)
print(f"Two winners: {winners}")