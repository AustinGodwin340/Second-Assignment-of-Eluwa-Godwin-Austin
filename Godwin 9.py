question_bank = [
    
    ("What is the capital of France?", "Paris", "Easy", 5),
    ("How many days are in a leap year?", "366", "Easy", 5),
    ("What color do you get by mixing blue and yellow?", "Green", "Easy", 5),
    ("Which animal is known as the King of the Jungle?", "Lion", "Easy", 5),
    ("What is the opposite of the word 'Dark'?", "Light", "Easy", 5),
    
    ("What planet is closest to the Sun?", "Mercury", "Medium", 10),
    ("How many continents are there on Earth?", "7", "Medium", 10),
    ("What is the largest ocean on Earth?", "Pacific", "Medium", 10),
    ("Which element does 'O' stand for on the periodic table?", "Oxygen", "Medium", 10),
    ("What is the square root of 64?", "8", "Medium", 10),
    
    ("What is the rarest natural blood type in humans?", "AB-Negative", "Hard", 20),
    ("In what year did the Titanic sink?", "1912", "Hard", 20),
    ("Which country gifted the Statue of Liberty to the USA?", "France", "Hard", 20),
    ("What is the hardest natural substance on Earth?", "Diamond", "Hard", 20),
    ("How many bones are in an adult human body?", "206", "Hard", 20)
]

def run_quiz(level):
    level = level.title()
    
    # Filter questions
    filtered_questions = []
    for q in question_bank:
        if q[2] == level:
            filtered_questions.append(q)
            
    if len(filtered_questions) == 0:
        print("Invalid difficulty level chosen!")
        return

    total_score = 0
    maximum_possible_points = 0
    correct_answers_count = 0
    
    print(f"\n=== Starting the {level} Quiz! ===")
    print("Note: Answers are case-insensitive.\n")
    
    for q in filtered_questions:
        question_text = q[0]
        correct_answer = q[1]
        points_worth = q[3]
        
        maximum_possible_points += points_worth
        
        print(question_text)
        user_answer = input("Your Answer: ")
        
        if user_answer.strip().lower() == correct_answer.lower():
            print(f"Correct! You earned {points_worth} points.\n")
            total_score += points_worth
            correct_answers_count += 1
        else:
            print(f"Incorrect. The correct answer was: {correct_answer}\n")
            
    total_questions = len(filtered_questions)
    percentage = (correct_answers_count / total_questions) * 100
    
    print("--- QUIZ OVER ---")
    print(f"You answered {correct_answers_count}/{total_questions} correctly.")
    print(f"Total Points Earned: {total_score} out of {maximum_possible_points} ({percentage:.1f}%)")
    
    if percentage == 100:
        print("Perfect Score! You are a master genius!")
    elif percentage >= 80:
        print("Outstanding performance! Magnificent job!")
    elif percentage >= 50:
        print("Good effort! You passed, but there's room to grow.")
    else:
        print("Better luck next time! Keep studying and try again.")
    print("-----------------\n")

while True:
    print("Welcome to the Ultimate Trivia Quiz!")
    choice = input("Select difficulty (Easy, Medium, Hard) or type 'exit' to quit: ")
    
    if choice.strip().lower() == 'exit':
        print("Thanks for playing! Goodbye.")
        break
    else:
        run_quiz(choice)