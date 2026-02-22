def player(prev_play, opponent_history=[]):

    # Store opponent previous move
    if prev_play != "":
        opponent_history.append(prev_play)

    # First move (no history yet)
    if len(opponent_history) == 0:
        return "R"

    # Function to beat opponent move
    def counter(move):
        if move == "R":
            return "P"
        elif move == "P":
            return "S"
        elif move == "S":
            return "R"

    # Find opponent's most common move
    most_common = max(set(opponent_history), key=opponent_history.count)

    # Play the move that beats it
    return counter(most_common)
