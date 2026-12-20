rooms = {
	"Foyer": {"West": "Hallway"},
	"Hallway": {"East": "Foyer", "South": "Living Room"},
	"Living Room": {"North": "Hallway", "West": "Dining Room", "South": "Kitchen", "East": "Bedroom"},
	"Dining Room": {"East": "Living Room"},
	"Kitchen": {"North": "Living Room", "East": "Laundry Room"},
	"Laundry Room": {"West": "Kitchen"},
	"Bedroom": {"West": "Living Room", "North": "Conservatory"},
	"Conservatory": {"South": "Bedroom"}
}

room_items = {
	"Hallway": "Book",
	"Living Room": "Shield",
	"Dining Room": "Potion",
	"Kitchen": "Cannon",
	"Laundry Room": "Salt Bomb",
	"Bedroom": "Health Potion",
	"Conservatory": "Princess"
}

required_items = ["Book", "Shield", "Potion", "Cannon", "Salt Bomb", "Health Potion"]

current_room = "Foyer"
inventory = []

print("Welcome to the Adventure Game! Defeat Shio and rescue Princess Akari!")

while True:
	print(f"\nYou are currently in the: {current_room}")

	if current_room == "Conservatory":
		if len(inventory) == len(required_items):
			print("\n===============================")
			print("Victory! You have defeated Shio and rescue Princess Akari!")
			print("=================================")
			break
		else:
			print("\nYou entered the final room without all the required items!")
			print("Shio defeated you. Game Over!")
			break

	if current_room in room_items:
		item = room_items[current_room]
		print(f"You see a {item} here.")

	command = input("Enter your move:").strip().split()

	if not command:
		continue

	action = command[0].title()

	if action == "Go" and len(command) > 1:
		direction = command[1].title()
		if direction in rooms[current_room]:
			current_room = rooms[current_room][direction]
		else:
			print(f"You can't go that way!")

	elif action == "Get" and len(command) > 1:
		target_item = " ".join(command[1:]).title()
		if current_room in room_items and room_items[current_room] == target_item:
			inventory.append(target_item)
			print(f"You picked up the {target_item}")
			del room_items[current_room]
		else:
			print("That item isn't here!")

	elif action == "Exit":
		print("Thanks for playing!")
		break

move = input("What is your move? ").strip()

if move in rooms[current_room]:
	current_room = rooms[current_room][move]
	print(f"You have moved to the {current_room}.")
else:
	print("Invalid command! You cannot go that way")