from questions import questions
from results import get_verdict
import random
score=0
random.shuffle(questions)
for q in questions:
    answer=input(q["question"]+"(yes/no):").lower()
    if answer=="yes":
        score += q["suspicion"]
print("Analyzing truth patterns.....")
if score<30:
    verdict="You're innocent"
elif score<70:
    verdict="Not so innocent"
else:
    verdict="Not innocent at all"
verdict=get_verdict(score)
print("Your suspicion score is:",score)
print("Verdict:",verdict)
