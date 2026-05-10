import random

questions = {
	"what is the keyword to define a function in Python" : "def",
	"which data type is used to store True or False values" : "boolean",
	"what is the correct file extension for Python files?" : ".py",
	"Which symbol is used to comment in Python" : "#",
	"what function is used to get input from the user" : "input",
	"how do you start a for  loop in Python" : "for",
	"What is the output for 2 ** 3 in Python" : "8",
	"What keyword is used to import a module in Python?" : "import",
	"What does the len() function return" : "length",
	"What is the result of 10 // 3 in Python?" : "3"
}

def python_trivia_game():
	random_question = list(questions.keys())
	total_questions = 5
	score = 0

	selected_question = random.sample(random_question, total_questions)

	for idx, question in enumerate(selected_question):
		print(f"Question {idx + 1}: {question}")
		user_answer = input("Answer: ").lower().strip()
		correct_answer = questions[question]

		if user_answer == correct_answer.lower():
			print("Correct!\n")
			score += 1
		else:
			print(f"Wrong. The correct answer was {correct_answer}.\n")

	print(f"Game Over! You scored {score} out of {total_questions} questions.")



python_trivia_game()