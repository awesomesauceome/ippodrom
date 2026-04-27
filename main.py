import pygame
import random

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Мазина Алина АА-25-07')
run = True
clock = pygame.time.Clock()
fps = 30
whistle = pygame.mixer.Sound('sounds/whistle.mp3')
win = pygame.mixer.Sound('sounds/win.mp3')
cokot = pygame.mixer.Sound('sounds/cokot-kopyt.mp3')
crowd = pygame.mixer.Sound('sounds/crowd.mp3')
crowd.set_volume(0.2)
lost = pygame.mixer.Sound('sounds/lost.mp3')
bg = pygame.image.load('sprites/bg/bg.png')
line = pygame.image.load('sprites/bg/line.png')
title = pygame.image.load('sprites/bg/title.png')
chooseplayer = pygame.image.load('sprites/bg/chooseplayer.png')
winpic = pygame.image.load('sprites/bg/win.png')
lostpic = pygame.image.load('sprites/bg/lost.png')
chooseplayer_rect = chooseplayer.get_rect()
winpic_rect = winpic.get_rect()
lostpic_rect = lostpic.get_rect()
title_rect = title.get_rect()
line_rect = line.get_rect()
bg_rect = bg.get_rect()
screen.blit(bg, bg_rect)
screen.blit(line, line_rect)
pygame.display.update()
v1, v2, v3 = (random.randint(2, 5),
              random.randint(2, 5),
              random.randint(2, 5))


class Pony(pygame.sprite.Sprite):

    def __init__(self, size, center, name, mode, num, speed=0):
        pygame.sprite.Sprite.__init__(self)
        self.size = size
        self.num = num
        self.name = name
        self.mode = mode
        self.anim = [pygame.image.load(f'sprites/{name}/{mode}/pixil-frame-{i}.png') for i in range(num)]
        self.speed = speed
        self.image = self.anim[0]
        self.rect = self.image.get_rect()
        self.rect.center = center
        self.frame = 0
        self.last_update = pygame.time.get_ticks()
        self.frame_rate = 180
        self.finished = False
        self.change1 = False
        self.change2 = False

    def update(self):
        self.rect.center = (self.rect.center[0]+self.speed, self.rect.center[1])
        if self.rect.center[0] >= 785:
            if not self.finished:
                finish()
                self.finished = True
        elif self.rect.center[0] >= 470:
            if not self.change2:
                self.change2 = True
                self.change_speed()
        elif self.rect.center[0] >= 330:
            if not self.change1:
                self.change1 = True
                self.change_speed()
        now = pygame.time.get_ticks()
        if now - self.last_update > self.frame_rate:
            self.last_update = now
            self.frame += 1
            if self.frame == len(self.anim):
                self.frame = 0

            self.image = self.anim[self.frame]

    def change_speed(self):
        if not self.change2:
            self.speed = random.randint(1, 4)
        else:
            self.speed = random.randint(2, 5)


fun = Pony(size=(800,600), center=(90,150), name='fun', num=4, mode='idle')
sad = Pony(size=(800,600), center=(90,290), name='sad', num=4, mode='idle')
pinkie = Pony(size=(800,600), center=(90,420), name='pinkie', num=2, mode='idle')


class Crowd(pygame.sprite.Sprite):

    def __init__(self, center,image, height, speed):
        pygame.sprite.Sprite.__init__(self)
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = center
        self.height = height
        self.speed = speed

    def update(self):
        self.rect.center = (self.rect.center[0], self.rect.center[1] - self.speed)
        if self.rect.center[1] <= (320 - self.height) or self.rect.center[1] >= 330+self.height:
            self.speed *= -1


crowd1 = Crowd(center=(400, 330), image=pygame.image.load('sprites/bg/crowd1.png'), height=9, speed=2)
crowd2 = Crowd(center=(400, 320), image=pygame.image.load('sprites/bg/crowd2.png'), height=15, speed=3)
crowd3 = Crowd(center=(400, 310), image=pygame.image.load('sprites/bg/crowd3.png'), height=18, speed=4)


def start(choose):

    whistle.play()
    cokot.play()
    fun.speed = v1
    sad.speed = v2
    pinkie.speed = v3

    fun.frame = 0
    sad.frame = 0
    pinkie.frame = 0

    fun.anim = [pygame.image.load(f'sprites/fun/running/pixil-frame-{i}.png') for i in range(7)]
    sad.anim = [pygame.image.load(f'sprites/sad/running/pixil-frame-{i}.png') for i in range(7)]
    pinkie.anim = [pygame.image.load(f'sprites/pinkie/running/pixil-frame-{i}.png') for i in range(7)]


def finish():
    global flag_lost
    global flag_win

    cokot.stop()
    fun.speed = 0
    sad.speed = 0
    pinkie.speed = 0

    fun.frame = 0
    sad.frame = 0
    pinkie.frame = 0

    fun.anim = [pygame.image.load(f'sprites/fun/idle/pixil-frame-{i}.png') for i in range(4)]
    sad.anim = [pygame.image.load(f'sprites/sad/idle/pixil-frame-{i}.png') for i in range(4)]
    pinkie.anim = [pygame.image.load(f'sprites/pinkie/idle/pixil-frame-{i}.png') for i in range(2)]

    if n == max(v1, v2, v3):
        win.play()
        flag_win = True
    else:
        lost.play()
        flag_lost = True

f = True
fsound = True
flag_win = False
flag_lost = False
while run:
    if fsound:
        crowd.play()
        fsound = False
    clock.tick(fps)
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            run = False
        if e.type == pygame.MOUSEBUTTONDOWN:
            if f:
                if e.button == 1:
                    n = 0
                    if 20 <= e.pos[0] <= 100 and 120 <= e.pos[1] <= 180:
                        n = v1
                    elif 20 <= e.pos[0] <= 100 and 250 <= e.pos[1] <= 310:
                        n = v2
                    elif 20 <= e.pos[0] <= 100 and 370 <= e.pos[1] <= 440:
                        n = v3
                    if n != 0:
                        start(n)
                        f = False

    screen.blit(bg, bg_rect)
    screen.blit(title, title_rect)
    if f:
        screen.blit(chooseplayer, chooseplayer_rect)

    screen.blit(fun.image, fun.rect)
    screen.blit(sad.image, sad.rect)
    screen.blit(pinkie.image, pinkie.rect)
    screen.blit(line, line_rect)
    screen.blit(crowd3.image, crowd3.rect)
    screen.blit(crowd2.image, crowd2.rect)
    screen.blit(crowd1.image, crowd1.rect)

    if flag_win:
        screen.blit(winpic, winpic_rect)
    if flag_lost:
        screen.blit(lostpic, lostpic_rect)

    pygame.display.update()
    fun.update()
    sad.update()
    pinkie.update()

    crowd1.update()
    crowd2.update()
    crowd3.update()



pygame.quit()