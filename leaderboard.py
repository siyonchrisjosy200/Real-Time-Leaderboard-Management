import json
from heap_sort import heap_sort
from binary_search import binary_search

def load_players():
    with open("players.json", "r") as file:
        return json.load(file)

def show_leaderboard():
    players = load_players()
    players = heap_sort(players)

    print("\nREAL-TIME LEADERBOARD")
    print("---------------------")

    for rank, player in enumerate(players, 1):
        print(rank, player["name"], player["score"])

def search_player():
    players = load_players()
    players.sort(key=lambda p: p["name"].lower())

    name = input("Enter player name: ")
    result = binary_search(players, name)

    if result != -1:
        print("Player found:", players[result])
    else:
        print("Player not found!")

if __name__ == "__main__":
    while True:
        print("\n1. Display Leaderboard")
        print("2. Search Player")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            show_leaderboard()
        elif choice == "2":
            search_player()
        elif choice == "3":
            break
        else:
            print("Invalid choice!")
