import pygame
import numpy as np
from database import get_connection


pygame.init()
screen = pygame.display.set_mode((800, 500))
pygame.display.set_caption("Smart Quiz System")
font = pygame.font.Font(None, 32)


# Ask username
username = input("Enter your name: ")


questions = [
("Python is an interpreted language?", "YES"),
("HTML is a programming language?", "NO"),
("NumPy is used for calculations?", "YES"),
("Python supports OOP?", "YES"),
("Python is only for web development?", "NO")
]


answers = []
q_index = 0
score_saved = False


running = True
while running:
 screen.fill((40, 40, 80))


if q_index < len(questions):
 q_text = font.render(questions[q_index][0], True, (255, 255, 255))
 screen.blit(q_text, (100, 200))


 screen.blit(font.render("Press Y for YES", True, (0, 255, 0)), (100, 260))
 screen.blit(font.render("Press N for NO", True, (255, 0, 0)), (100, 300))
 
else:
 result = np.array(answers)
correct = np.sum(result)
wrong = len(answers) - correct
score = correct * 10


screen.blit(font.render(f"Quiz Over! Score: {score}", True, (255, 255, 0)), (100, 220))
screen.blit(font.render(f"Correct: {correct} Wrong: {wrong}", True, (255, 255, 255)), (100, 260))


if not score_saved:
 conn = get_connection()
cur = conn.cursor()
cur.execute("INSERT INTO users(username) VALUES(%s)", (username,))
user_id = cur.lastrowid
cur.execute("INSERT INTO scores(user_id, score, correct, wrong) VALUES(%s,%s,%s,%s)",
(user_id, score, correct, wrong))
conn.commit()
conn.close()
score_saved = True


pygame.display.update()


for event in pygame.event.get():
 if event.type == pygame.QUIT:
  running = False
pygame.quit()
