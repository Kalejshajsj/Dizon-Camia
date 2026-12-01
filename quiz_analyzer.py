import statistics

scores = []

for scoring in range(1,6):
        scores.append(int(input(f"Enter score {scoring}: ")))

original_scores = scores

print("===SCORES REPORT===")
print(f"Quiz scores: {scores}")

print(f"Number of Quizzes: {len(scores)}")

print(f"Total score: {sum(scores)}")

average_score = sum(scores) / len(scores)
print(f"Average score: {average_score:.2f}")

print(f"Highest score: {max(scores)}")

print(f"Lowest score: {min(scores)}")

print(f"Ascending scores: {sorted(scores)}")

print(f"Descending scores: {sorted(scores, reverse=True)}")

print(f"Original scores: {original_scores}")


