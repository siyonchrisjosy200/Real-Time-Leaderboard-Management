def binary_search(players, name):
    low = 0
    high = len(players) - 1

    while low <= high:
        mid = (low + high) // 2

        current = players[mid]["name"].lower()

        if current == name.lower():
            return mid
        elif current < name.lower():
            low = mid + 1
        else:
            high = mid - 1

    return -1
