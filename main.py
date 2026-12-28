
import json
from heap_sort import heap_sort
from binary_search import binary_search

FILE = "players.json"

def load_players():
    with open(FILE, "r") as f:
        return json.load(f)

def save_players(players):
    with open(FILE, "w") as f:
        json.dump(players, f, indent=4)

def display_leaderboard():
    players = load_players()
    ranked = heap_sort(players)

    print("\n===== REAL-TIME LEADERBOARD =====")
    for rank, player in enumerate(ranked, 1):
        print(f"{rank}. {player['name']} - {player['score']}")

def search_player():
    players = load_players()
    players.sort(key=lambda p: p["name"].lower())

    name = input("Enter player name: ")
    result = binary_search(players, name)

    if result != -1:
        print("Player found:", players[result])
    else:
        print("Player not found!")

def add_player():
    players = load_players()
    name = input("Enter player name: ")
    score = int(input("Enter score: "))

    players.append({"name": name, "score": score})
    save_players(players)
    print("Player added successfully!")

def update_score():
    players = load_players()
    name = input("Enter player name: ")

    for player in players:
        if player["name"].lower() == name.lower():
            player["score"] = int(input("Enter new score: "))
            save_players(players)
            print("Score updated!")
            return

    print("Player not found!")

while True:
    print("\n1. Display Leaderboard")
    print("2. Search Player")
    print("3. Add Player")
    print("4. Update Score")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_leaderboard()
    elif choice == "2":
        search_player()
    elif choice == "3":
        add_player()
    elif choice == "4":
        update_score()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
