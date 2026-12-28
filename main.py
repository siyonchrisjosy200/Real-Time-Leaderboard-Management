import json
import os

FILE = "players.json"

def load_players():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_players(players):
    with open(FILE, "w") as f:
        json.dump(players, f, indent=4)

def heap_sort(players):
    n = len(players)

    def heapify(n, i):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < n and players[left]["score"] > players[largest]["score"]:
            largest = left

        if right < n and players[right]["score"] > players[largest]["score"]:
            largest = right

        if largest != i:
            players[i], players[largest] = players[largest], players[i]
            heapify(n, largest)

    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    for i in range(n - 1, 0, -1):
        players[0], players[i] = players[i], players[0]
        heapify(i, 0)

    players.reverse()
    return players

def binary_search(players, name):
    low = 0
    high = len(players) - 1

    while low <= high:
        mid = (low + high) // 2

        if players[mid]["name"].lower() == name.lower():
            return mid
        elif players[mid]["name"].lower() < name.lower():
            low = mid + 1
        else:
            high = mid - 1

    return -1

def display(players):
    print("\n===== REAL-TIME LEADERBOARD =====")
    for rank, player in enumerate(players, 1):
        print(rank, player["name"], "-", player["score"])

players = load_players()

while True:
    print("\n1. Add Player")
    print("2. Display Leaderboard")
    print("3. Search Player")
    print("4. Update Score")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter player name: ")
        score = int(input("Enter score: "))
        players.append({"name": name, "score": score})
        save_players(players)
        print("Player added successfully!")

    elif choice == "2":
        players = heap_sort(players)
        display(players)

    elif choice == "3":
        players.sort(key=lambda p: p["name"].lower())
        name = input("Enter player name to search: ")
        result = binary_search(players, name)

        if result != -1:
            print("Player found:", players[result])
        else:
            print("Player not found!")

    elif choice == "4":
        name = input("Enter player name: ")
        for player in players:
            if player["name"].lower() == name.lower():
                player["score"] = int(input("Enter new score: "))
                save_players(players)
                print("Score updated!")
                break
        else:
            print("Player not found!")

    elif choice == "5":
        break

    else:
        print("Invalid choice!")
