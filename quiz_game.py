# Welcome message and game instructions
print("==========================================")
print("Welcome to the Python Pioneer Trivia Game!")
print("==========================================")
print("Instructions: Answer the multiple-choice questions by typing a, b, c, or d.\n")

# Get user's name (String data type)
user_name = input("Enter your name to begin: ")
print(f"\nHello, {user_name}! Let's test your Python knowledge.\n")

# Continuous game loop using while
while True:
    # Initialize score to 0 (Integer data type)
    score = 0

    # --- Question 1 ---
    q1 = "1. Who created the Python programming language?"
    options1 = "a) Dennis Ritchie\nb) Guido van Rossum\nc) James Gosling\nd) Bjarne Stroustrup"
    print(q1)
    print(options1)
    ans1 = input("Your answer (a/b/c/d): ").lower()

    if ans1 == "b":
        print("Correct!\n")
        score += 1  # Increment score using += operator
    else:
        print("Incorrect. The right answer was b) Guido van Rossum.\n")

    # --- Question 2 ---
    q2 = "2. In which year was Python first released?"
    options2 = "a) 1989\nb) 1991\nc) 1995\nd) 2000"
    print(q2)
    print(options2)
    ans2 = input("Your answer (a/b/c/d): ").lower()

    if ans2 == "b":
        print("Correct!\n")
        score += 1
    else:
        print("Incorrect. The right answer was b) 1991.\n")

    # --- Question 3 ---
    q3 = "3. Which of the following is a key feature of Python?"
    options3 = "a) Compiled language only\nb) Complex syntax\nc) Interpreted and dynamically typed\nd) Platform dependent"
    print(q3)
    print(options3)
    ans3 = input("Your answer (a/b/c/d): ").lower()

    if ans3 == "c":
        print("Correct!\n")
        score += 1
    else:
        print("Incorrect. The right answer was c) Interpreted and dynamically typed.\n")

    # --- Question 4 ---
    q4 = "4. Which function is used to display output on the screen in Python?"
    options4 = "a) input()\nb) show()\nc) display()\nd) print()"
    print(q4)
    print(options4)
    ans4 = input("Your answer (a/b/c/d): ").lower()

    if ans4 == "d":
        print("Correct!\n")
        score += 1
    else:
        print("Incorrect. The right answer was d) print().\n")

    # --- Question 5 ---
    q5 = "5. What is the correct file extension for Python files?"
    options5 = "a) .pt\nb) .pyt\nc) .py\nd) .python"
    print(q5)
    print(options5)
    ans5 = input("Your answer (a/b/c/d): ").lower()

    if ans5 == "c":
        print("Correct!\n")
        score += 1
    else:
        print("Incorrect. The right answer was c) .py.\n")

    # Display final score and custom message based on performance
    print("==========================================")
    print(f"Quiz Over, {user_name}! Your final score is: {score}/5")

    if score == 5:
        print("Excellent job! You are a true Python Pioneer!")
    elif score >= 3:
        print("Good effort! You have a solid understanding of Python.")
    else:
        print("You need more practice. Keep learning!")
    print("==========================================\n")

    # Ask the user if they want to play again
    play_again = input("Would you like to play again? (yes/no): ").lower()
    
    if play_again == "yes":
        print("\nRestarting the game...\n")
    elif play_again == "no":
        print(f"\nThank you for playing, {user_name}! Goodbye!")
        break
    else:
        print("\nInvalid input. Exiting the game. Thank you for playing!")
        break