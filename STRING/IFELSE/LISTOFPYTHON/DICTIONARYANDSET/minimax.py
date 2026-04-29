def minimax(depth, node_index, is_max, scores, height):
    # If leaf node reached
    if depth == height:
        return scores[node_index]

    if is_max:  # Maximizer's turn
        return max(
            minimax(depth + 1, node_index * 2, False, scores, height),
            minimax(depth + 1, node_index * 2 + 1, False, scores, height)
        )
    else:  # Minimizer's turn
        return min(
            minimax(depth + 1, node_index * 2, True, scores, height),
            minimax(depth + 1, node_index * 2 + 1, True, scores, height)
        )

# Example usage:
import math
scores = [3, 5, 2, 9]  # Leaf values
height = int(math.log2(len(scores)))
best = minimax(0, 0, True, scores, height)
print("The optimal value is:", best)