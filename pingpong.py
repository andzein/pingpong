from pygame import *
from random import randint

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        # Вызываем конструктор класса (Sprite):
        sprite.Sprite.__init__(self)

        # каждый спрайт должен хранить свойство image - изображение
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed

        # каждый спрайт должен хранить свойство rect - прямоугольник, в который он вписан
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
 
  # метод, отрисовывающий героя на окне
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    # метод для управления спрайтом стрелками клавиатуры
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
    def update_T(self):
        keys = key.get_pressed()
        if keys[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        elif keys[K_d] and self.rect.x < win_width - 165:
            self.rect.x += self.speed
    def update_D(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        elif keys[K_RIGHT] and self.rect.x < win_width - 165:
            self.rect.x += self.speed

class Ball(GameSprite):
    # метод для управления спрайтом стрелками клавиатуры
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        GameSprite.__init__(self, player_image, player_x, player_y, size_x, size_y, player_speed)
        self.speed_x = player_speed
        self.speed_y = player_speed

win_width = 700
win_height = 700
display.set_caption("pingpong")
window = display.set_mode((win_width, win_height))
background = transform.scale(image.load('galaxy.jpg'), (win_width, win_height))

fps = time.Clock()

raketka1 = Player('ufo.png', 300,100, 160, 50, 4)
raketka2 = Player('ufo.png', 300,550, 160,50, 4)
ball = Ball('pngtree-ping-pong-ball-background-png-image_11090596 (1).png', 300,300, 80, 80, 2)

win = GameSprite('win.jpg',0,0,win_width,win_height/2,0)
lose = GameSprite('lose.jpg',0,0,win_width,win_height/2,0)

finish = False
run = True
ball_x = 3
ball_y = 3

while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
    if not finish:    
        ball.rect.x += ball_x
        ball.rect.y += ball_y
        if ball.rect.x > win_width - 80 or ball.rect.x < 0:
            ball_x *= -1
        if sprite.collide_rect(raketka1,ball) or sprite.collide_rect(raketka2,ball):
            ball_y *= -1
        if ball.rect.y < 0:
            finish = True
            lose.rect.y = 0
            win.rect.y = win_height/2
        if ball.rect.y > win_height:
            finish = True
            lose.rect.y = win_height/2
            win.rect.y = 0
        
        window.blit(background,(0,0))
        raketka1.reset()
        raketka1.update_T()
        raketka2.reset()
        raketka2.update_D()
        ball.reset()
    else:
        win.reset()
        lose.reset()

    fps.tick(60)

    display.update()