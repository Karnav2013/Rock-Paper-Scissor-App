import pygame
import random
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.withdraw()

pygame.init()
WIDTH, HEIGHT = 400, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rock Paper Scissor App")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (70, 130, 180)
GREEN = (34, 139, 34)
RED = (178, 34, 34)

font = pygame.font.SysFont("arial", 22)
result_font = pygame.font.SysFont("arial", 26, bold=True)

choices = ["Rock", "Paper", "Scissor"]

rock_btn = pygame.Rect(50, 250, 90, 40)
paper_btn = pygame.Rect(155, 250, 90, 40)
scissor_btn = pygame.Rect(260, 250, 90, 40)

user_choice = ""
computer_choice = ""
result = ""

def check_winner(user, comp):
    if user == comp:
        return "It's a Tie!"
    elif (user == "Rock" and comp == "Scissor") or \
         (user == "Paper" and comp == "Rock") or \
         (user == "Scissor" and comp == "Paper"):
        return "🎉 You Win!"
    else:
        return "😢 Computer Wins!"

running = True
while running:
    screen.fill(WHITE)

    title = font.render("Rock Paper Scissors Game", True, BLACK)
    screen.blit(title, (70, 30))

    user_text = font.render(f"Your Choice: {user_choice}", True, BLACK)
    comp_text = font.render(f"Computer: {computer_choice}", True, BLACK)
    screen.blit(user_text, (40, 90))
    screen.blit(comp_text, (40, 130))

    result_text = result_font.render(result, True, RED if "Computer" in result else GREEN)
    screen.blit(result_text, (110, 180))

    pygame.draw.rect(screen, BLUE, rock_btn)
    pygame.draw.rect(screen, BLUE, paper_btn)
    pygame.draw.rect(screen, BLUE, scissor_btn)

    screen.blit(font.render("Rock", True, WHITE), (65, 258))
    screen.blit(font.render("Paper", True, WHITE), (168, 258))
    screen.blit(font.render("Scissor", True, WHITE), (262, 258))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if rock_btn.collidepoint(event.pos):
                user_choice = "Rock"
            elif paper_btn.collidepoint(event.pos):
                user_choice = "Paper"
            elif scissor_btn.collidepoint(event.pos):
                user_choice = "Scissor"

            if user_choice:
                computer_choice = random.choice(choices)
                result = check_winner(user_choice, computer_choice)

    pygame.display.update()

pygame.quit()