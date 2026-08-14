from quiz_data import get_questions
import random, datetime
question_bank = get_questions()
print(question_bank,)

random.shuffle(question_bank)
print("=" * 60)
print(" ")
print(question_bank)


questions_only = []
answers_only = []

for question in question_bank:
    questions_only.append(question[0])
    answers_only.append(question[1])

print(questions_only)
print(questions_only)

def ask(question):
    response = input(f"{question} :")
    return response



for que in question_bank:
    answer = ask(que)
    print(answer)

while True:
    for que in questions_only:
        ans = ask(que)
        print(ans)

    break
for correct_answers in answers_only:
    for res in user_responses:
        if resp == corr_ans:
          print("correct")
        




