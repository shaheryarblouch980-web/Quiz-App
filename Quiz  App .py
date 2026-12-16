quiz = {"Pakistan ka darul hukumat?": "islamabad", "2 + 2 * 2 = ?": "6"}
score = 0
for q, ans in quiz.items():
   
 if input(q + " ").strip().lower() == ans:
   score += 1
print(f"Aapka Total Score: {score}/{len(quiz)}")