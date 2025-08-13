import pygame
pygame.init()
WIDTH = 600
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH,HEIGHT))
screen.fill("Black")
pygame.display.update()


candycrush = pygame.image.load("match the words GAME/CANDY CRUSH.jpg")
screen.blit(candycrush,(150,100))


subway_surf = pygame.image.load("match the words GAME/SUBWAY SURF.png")
screen.blit(subway_surf,(350,-100))



ludo = pygame.image.load("match the words GAME/LUDO.png")
screen.blit(ludo,(150,00))


temple_run = pygame.image.load("match the words GAME/TEMPLE RUN.png")
screen.blit(temple_run,(150,-500))
pygame.display.update()







run = True

while run:
    for i in pygame.event.get():
          if i.type == pygame.QUIT:
             run = False
























































