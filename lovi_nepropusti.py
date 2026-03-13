from pygame import *
from random import *
import os
from threading import Timer
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, width,height):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (width, height))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x 
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_d] and self.rect.x < width - 70:
            self.rect.x += self.speed
class Enemy(GameSprite):
    def update(self): 
        self.rect.y += self.speed
        if self.rect.y > height:
            self.rect.x = randint(80, 500)
            self.rect.y = -50
width = 700
height = 500

window = display.set_mode((width, height))
display.set_caption("Лови не пропусти")
background = transform.scale(image.load('forest.png'), (width, height))
player = Player('backet.png', 250,300,5, 120,120)
finish = False 
game = True  
clock = time.Clock()
FPS = 60
snowballs = sprite.Group()
pingies = sprite.Group()
font.init()
for i in range(4):
    pingie = Enemy('Pingui.png', randint(0,400),-40, randint(1,4), 80,80)
    pingies.add(pingie)

fontik = font.Font('PixelifySans-VariableFont_wght.ttf', 30)
fontik_b = font.Font('PixelifySans-VariableFont_wght.ttf', 60)
win = fontik_b.render('POBEDA!!!', True, (0,255,0))
lose = fontik_b.render('PORAGENIYE!', True, (180,0,0))
score = 0
l  = 0
for i in range(6):
    snowball = Enemy('snowball.png', randint(0,80), -40, randint(1, 4), 80, 50)
    snowballs.add(snowball)
life = 5
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False 
        elif e.type == KEYDOWN:
            if e.key == K_SPACE and sprite.spritecollide(player, pingies, False):
                sprite.spritecollide(player,pingies, True)
                score +=1

    if finish != True:
        window.blit(background, (0, 0))
        snowballs.update()
        player.reset()
        player.update()
        snowballs.draw(window)
        pingies.update()
        pingies.draw(window)
        if sprite.spritecollide(player, snowballs, False):
            sprite.spritecollide(player,snowballs, True)
            life -=1
        if score >= 3:
            finish = True
            window.blit(win,(200,200))

        elif life < 1:
            finish = True
            window.blit(lose,(175,220))
        text = fontik.render(str(life), True, 'purple')
        text1 = fontik.render('Lifes:', True, 'purple')
        e_killed = fontik.render('Pingies saved:', True, 'purple')
        e_num = fontik.render(str(score), True, 'purple')
        window.blit(text, (110,10))
        window.blit(text1, (10,10))
        window.blit(e_killed, (160,10))
        window.blit(e_num, (415,10))
    display.update()
    clock.tick(FPS)