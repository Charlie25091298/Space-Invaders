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
bullets1 = []
bullets2 = []

health1 = 5
health2 = 5

def draw() :
    global health1
    global health2
    for bullet in bullets1 :
        pygame.draw.rect(screen,"red",bullet)
        bullet.x += 1
        if bullet.colliderect(spaceship2.rect) :
            bullets1.remove(bullet)
            health2 -= 1
        if bullet.x > 800 :
            bullets1.remove(bullet)    
    for bullet in bullets2 :
        pygame.draw.rect(screen,"yellow",bullet)
        bullet.x -= 1
        if bullet.colliderect(spaceship1.rect) :
            bullets2.remove(bullet)
            health1 -= 1
        if bullet.x < 0 :
            bullets2.remove(bullet)    

gameover = False

while run == True :
    screen.blit(space,(0,0))
    pygame.draw.line(screen,"black",(400,0),(400,600),20)
    font = pygame.font.SysFont("comic sans",45)
    Gameoverfont = pygame.font.SysFont("comic sans",50)
    healthtext1 = font.render(f"Health:{health1}",True,"white")
    pygame.draw.line(screen,"black",(400,0),(400,600),20)
    healthtext2 = font.render(f"Health:{health2}",True,"white")
    screen.blit(healthtext1,(0,0))
    screen.blit(healthtext2,(420,0))
    if health1 == 0 :
        gameover1 = Gameoverfont.render("Game over! Player 2 wins!",True,"white")
        screen.blit(gameover1,(0,200))
        gameover = True
        pygame.display.update()
        pygame.time.delay(5000)
        run = False
        
    elif health2 == 0 :
        gameover2 = Gameoverfont.render("Game over! Player 1 wins!",True,"white") 
        screen.blit(gameover2,(0,200))
        gameover = True
        pygame.display.update()
        pygame.time.delay(5000)
        run = False 

    spritegroup.draw(screen)
    draw()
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
    if spaceship2.rect.left < 400 :
        spaceship2.rect.left +=1
    if spaceship2.rect.right > 800 :
        spaceship2.rect.right -=1
    if spaceship2.rect.top < 0 :
        spaceship2.rect.top +=1
    if spaceship2.rect.bottom > 600 :
        spaceship2.rect.bottom -=1      
    for event in pygame.event.get() :
        if event.type == pygame.KEYDOWN :
            if event.key == pygame.K_q :    
                bullet2 = pygame.Rect(spaceship2.rect.x,spaceship2.rect.y + 30,10,5)
                bullets2.append(bullet2)
            if event.key == pygame.K_SPACE :
                bullet1 = pygame.Rect(spaceship1.rect.x,spaceship1.rect.y + 30,10,5)
                bullets1.append(bullet1)
        if event.type == pygame.QUIT :
            run = False
        


    pygame.display.update()            
