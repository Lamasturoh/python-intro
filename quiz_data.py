question_bank = [
    ("what is html?", "hypertext ml"), 
    ("what is css?", "cascading s sh"), 
    ("what is http?", "hypertext tr pr"),
    ("what is api?", "application programming interface"),
    ("what is RAG?", "retrieval augumented generation")]
def get_questions():
    return question_bank
questions = get_questions()
print(questions)