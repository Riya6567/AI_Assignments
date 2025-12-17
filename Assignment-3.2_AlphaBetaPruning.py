# Minimax with Alpha-Beta Pruning

def minimax(depth, node_index, is_max, values, alpha, beta):
    # Terminal condition
    if depth == 3:
        return values[node_index]

    if is_max:
        best = -1000
        for i in range(2):
            val = minimax(depth + 1, node_index * 2 + i,
                          False, values, alpha, beta)
            best = max(best, val)
            alpha = max(alpha, best)

            if beta <= alpha:
                break  # Beta cut-off
        return best

    else:
        best = 1000
        for i in range(2):
            val = minimax(depth + 1, node_index * 2 + i,
                          True, values, alpha, beta)
            best = min(best, val)
            beta = min(beta, best)

            if beta <= alpha:
                break  # Alpha cut-off
        return best


# Leaf values
values = [3, 5, 6, 9, 1, 2, 0, -1]

# Initial call
optimal_value = minimax(0, 0, True, values, -1000, 1000)

print("Optimal value using Alpha-Beta Pruning:", optimal_value)
