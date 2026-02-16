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

win_width = 700
win_height = 700
display.set_caption("pingpong")
window = display.set_mode((win_width, win_height))
background = transform.scale(image.load('galaxy.jpg'), (win_width, win_height))

roketka1 = Player('ufo.png', 300,100, 160, 50, 10)
roketka2 = Player('ufo.png', 300,550, 160,50, 10)
ball = Player('pngtree-ping-pong-ball-background-png-image_11090596 (1).png', 300,300, 80, 80, 10)

run = True

while run:
    for e in event.get():
        if e.type == QUIT:
            run = False

    window.blit(background,(0,0))
    
    roketka1.reset()
    roketka2.reset()
    ball.reset()

    display.update()
