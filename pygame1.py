import pygame

pygame.init()

screen = pygame.display.set_mode((600,600))
screen.fill((170,20,0))
fon = pygame.font.Font(None, 49)
render = fon.render('Hello Guys im learnin Pygame!', True, (0,200,10))
pygame.display.set_caption('My first Project!')

clock = pygame.time.Clock()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.blit(render,(100,200))
    clock.tick(60)
    pygame.display.flip()
	

	
   
