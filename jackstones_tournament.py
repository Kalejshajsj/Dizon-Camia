scores = []

for i in range(1,5+1):
    score = int(input(f"Enter score {i}: "))
    if score < 0 or 10 < score:
        print("Invalid score, please try again")
        i -= 1
    else:
        scores.append(score)

original_scores = scores.copy()
print(f"Original Scores: {original_scores}")
print("Backup created")

choice = int(input("Enter your choice: "))

while choice != 12:
    if choice == 1:
        print(f"Current Scores: {scores}")
        choice = int(input("Enter your choice: "))

    if choice == 2:
        score = int(input(f"Enter score to add: "))
        if score < 0 or 10 < score:
            print("Invalid score, please try again")
        else:
            scores.append(score)
        print(f"Updated Scores: {scores}")
        choice = int(input("Enter your choice: "))


    if choice == 3:
        score = int(input(f"Enter score to add: "))
        indexing = int(input(f"Enter index of score to add: "))

        if score < 0 or 10 < score:
            print("Invalid score, please try again")
        else:
            scores.insert(indexing,score)
        print(f"Updated Scores: {scores}")
        choice = int(input("Enter your choice: "))


    if choice == 4:
        removal = int(input(f"Remove the first instance of which score?: "))
        scores.remove(removal)
        print(f"Updated Scores: {scores}")
        choice = int(input("Enter your choice: "))

    if choice == 5:
        removal = int(input(f"Remove which score? (use index): "))
        scores.pop(removal)
        print(f"Updated Scores: {scores}")
        choice = int(input("Enter your choice: "))

    if choice == 6:
        searching = int(input(f"Enter score to search: "))
        count = scores.count(searching)
        index = scores.index(searching)
        print(f"Occurrence amount: {count}")
        print(f"First Index: {index}")
        choice = int(input("Enter your choice: "))

    if choice == 7:
        print("===SCORE STATISTICS===")
        print(f"Scores: {scores}")
        print(f"Number of Scores: {len(scores)}")
        print(f"Total Scores: {sum(scores)}")
        print(f"Average Score: {sum(scores)/len(scores):.2f}")
        print(f"Highest Score: {max(scores)}")
        print(f"Lowest Score: {min(scores)}")
        choice = int(input("Enter your choice: "))

    if choice == 8:
        which_sort = str(input("Enter sorting order ([A] Ascending, [B] Descending): "))
        if which_sort == "A":
            print(f"Sorted Scores: {sorted(scores)}")
        elif which_sort == "B":
            print(f"Sorted Scores: {sorted(scores, reverse=True)}")
        else:
            print("Invalid sorting order, try again next time")
        choice = int(input("Enter your choice: "))

    if choice == 9:
        print(f"Reversed scores = {reversed(scores)}")
        choice = int(input("Enter your choice: "))

    if choice == 10:
        scores.clear()
        print("All scores have been cleared")
        print(f"Current Scores: {scores}")
        choice = int(input("Enter your choice: "))

    if choice == 11:
        print("Original Scores Successfully Restored")
        scores = original_scores
        print(f"Current Scores: {scores}")
        choice = int(input("Enter your choice: "))

    if choice == 12:
        print("See you soon!")

    else:
        print("Invalid choice, please try again")
        choice = int(input("Enter your choice: "))




















