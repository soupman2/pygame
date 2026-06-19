import pygame

pygame.init()

blue=(0,0,255)

scr=pygame.display.set_mode((800,600))
pygame.display.set_caption("games")

bg=pygame.image.load('images.jpg')
bg=pygame.transform.scale(bg,(800,600))

char=pygame.image.load('solid-circle-png-thumb16.png')
char=pygame.transform.scale(char, (100,100))

font=pygame.font.Font(None,25)
text=font.render("the game", True, blue)

charx=0
chary=0

running=True

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    scr.blit(bg, (0,0))
    scr.blit(char, (-30,50))
    scr.blit(text, (700,500))
    pygame.display.flip()