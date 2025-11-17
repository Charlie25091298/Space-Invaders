import pygame
pygame.init()

HEIGHT = 600
WIDTH = 800
TITLE = "Space Invaders"




spaceship1image = pygame.image.load("Spaceship1.png")
spaceship2image = pygame.image.load("Spaceship2.png")
space = pygame.image.load("Space.png")


screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption(TITLE)



        

class Spaceship(pygame.sprite.Sprite):
    def __init__(self,x,y,image,rotation):
        super().__init__()
        self.image = pygame.transform.scale(image,(70,70))
        self.image = pygame.transform.rotate(self.image,rotation)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

spaceship1 = Spaceship(195,300,spaceship1image,90)
spaceship2 = Spaceship(600,300,spaceship2image,270)

spritegroup = pygame.sprite.Group()
spritegroup.add(spaceship1)
spritegroup.add(spaceship2)

run = True
while run == True :
    screen.blit(space,(0,0))
    pygame.draw.line(screen,"black",(400,0),(400,600),20)
    spritegroup.draw(screen)
    keyspressed = pygame.key.get_pressed()
    if keyspressed[pygame.K_UP] :
        spaceship1.rect.y -= 1
    if keyspressed[pygame.K_DOWN] :
        spaceship1.rect.y += 1
    if keyspressed[pygame.K_LEFT] :
        spaceship1.rect.x -= 1
    if keyspressed[pygame.K_RIGHT] :
        spaceship1.rect.x += 1
    if keyspressed[pygame.K_w] :
        spaceship2.rect.y -= 1
    if keyspressed[pygame.K_s] :
        spaceship2.rect.y += 1
    if keyspressed[pygame.K_a] :
        spaceship2.rect.x -= 1
    if keyspressed[pygame.K_d] :
        spaceship2.rect.x += 1
    if spaceship1.rect.left < 0 :
        spaceship1.rect.left +=1
    if spaceship1.rect.right > 400 :
        spaceship1.rect.right -=1
    if spaceship1.rect.top < 0 :
        spaceship1.rect.top +=1
    if spaceship1.rect.bottom > 600 :
        spaceship1.rect.bottom -=1
    if spaceship2.rect.left < 0 :
        spaceship2.rect.left +=1
    if spaceship2.rect.right > 400 :
        spaceship2.rect.right -=1
    if spaceship2.rect.top < 0 :
        spaceship2.rect.top +=1
    if spaceship2.rect.bottom > 600 :
        spaceship2.rect.bottom -=1      

    for event in pygame.event.get() :
        if event.type == pygame.QUIT :
            run = False
        
    pygame.display.update()            
