

from pygame import *
from random import randint
from time import time as timer 

win_width = 700
win_height = 500
window = display.set_mode(
    (win_width, win_height)
)
display.set_caption('Alien Shooter Game')
back_ground = transform.scale(
    image.load('galaxy.jpg'),(win_width, win_height)
)
# mixer.init()
# mixer.music.load('space.ogg')
# mixer.music.play()

font.init()
font2 = font.Font(None,36)
win = font2.render('MISSION SUCCESS', True,(255,255,255))
lose = font2.render('MISSION FAILIURE', True,(180,0,0))
img_hero = 'rocket.png'
img_enemy = 'ufo.png'
img_bullet = 'laser.png'
img_enemy2 = 'asteroid.png'
life = 3
score = 0
goal = 20
fail = 3
lost = 0
class GameSprite(sprite.Sprite):
    def __init__(self,player_image,player_x,player_y,size_x,size_y,player_speed):
        sprite.Sprite.__init__(self)

        self.image = transform.scale(image.load(player_image), (size_x,size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image,(self.rect.x , self.rect.y))
class Player(GameSprite):
    def updates(self):
        keys = key.get_pressed()
        if keys[K_LEFT]and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT]and self.rect.x < win_width - 80:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet(img_bullet , self.rect.centerx, self.rect.top,3,70,-40   )
        bullets.add(bullet)

class Enemy(GameSprite):
   #enemy movement
   def update(self):
       self.rect.y += self.speed
       global lost
       #disappears upon reaching the screen edge
       if self.rect.y > win_height:
           self.rect.x = randint(80, win_width - 80)
           self.rect.y = 0
           lost = lost + 1
class Asteroid(GameSprite):
   #enemy movement
   def update(self):
       self.rect.y += self.speed
       #disappears upon reaching the screen edge
       if self.rect.y > win_height:
           self.rect.x = randint(80, win_width - 80)
           self.rect.y = 0



class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill



ship = Player(img_hero, 5, win_height - 100, 80, 100, 25)

monsters = sprite.Group()
for i in range(1, 6):
   monster = Enemy(img_enemy, randint(80, win_width - 80), -40, 40, 25, randint(1, 5))
   monsters.add(monster)
asteroids = sprite.Group()
for i in range(1,6):
    asteroid = Asteroid(img_enemy2, randint(80, win_width - 80), -40, 50, 45, randint(1, 20))
    asteroids.add(asteroid)

bullets = sprite.Group()

finish = False
run = True

rel_time = False
numb_fire = 0

fps = 60
while run:
    for e in event.get():
        if e.type == QUIT:
            run = False

        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
             
                if numb_fire <= 50 and rel_time == False:
                    numb_fire +=1
                    ship.fire()
                if numb_fire >= 50 and rel_time == False:
                    last_time = timer()
                    rel_time = True

    if not finish:
        window.blit(back_ground,(0,0))
        ship.updates()
        ship.reset()

        text = font2.render('Score:' + str(score), 1,(255,255,255))
        window.blit(text,(10,20))
        text2 = font2.render('miss:' + str(lost), 1,(255,255,255))
        window.blit(text2,(10,50))

        monsters.update()
        monsters.draw(window)
        asteroids.update()
        asteroids.draw(window)
        bullets.update()
        bullets.draw(window)

        if rel_time == True:
            now_time = timer()
            if now_time - last_time < 3:
                reload = font2.render('wait reload', 1,(150,0,0))
                window.blit(reload,(200,460))
            else:
                numb_fire = 0
                rel_time = False 

        colides = sprite.groupcollide(monsters,bullets,True,True)
        for c in colides:
            score += 1 
            monster = Enemy(img_enemy, randint(80, win_width - 80), -40, 40, 25, randint(1, 5))
            monsters.add (monster)
        if sprite.spritecollide(ship,monsters,False)or sprite.spritecollide(ship,asteroids,False):
            sprite.spritecollide(ship,monsters,True)
            sprite.spritecollide(ship,asteroids,True)
            life -= 1
        if lost >= fail or life == 0 :
            finish = True
            window.blit(lose,(200,200))
        if score >= goal :
            finish = True
            window.blit(win,(200,200))
        
        if life == 3:
            life_color = (0,150,0)
        if life == 2:
            life_color = (150,150,0)
        if life == 1:
            life_color = (150,0,0)

        text_life = font2.render(str(life), 1,life_color)
        window.blit(text_life,(650,10))
        display.update()
    
    else:   
        finish = False
        score = 0
        life = 3
        lost = 0
        for b in bullets:
            b.kill()
        for m in monsters:
            m.kill()
        for a in asteroids:
            a.kill()
        time.delay (3000)
        for i in range (1,6):
            monster = Enemy(img_enemy, randint(80, win_width - 80), -40, 40, 25, randint(1, 5))
            monsters.add (monster)
        for i in range(1,6):
            asteroid = Asteroid(img_enemy2, randint(80, win_width - 80), -40, 20, 100, randint(1, 20))
            asteroids.add(asteroid)


    time.delay (50)
    # clock.tick(fps)

