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
