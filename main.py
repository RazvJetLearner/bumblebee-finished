import pgzrun
from random import randint

WIDTH = 1000
HEIGHT = 750

score = 0
game_over = False

bee = Actor('bee')
bee.pos = 100,100

flower = Actor("flower")
flower.pos = 100,100

def draw():
    screen.blit("background", (0,0))
    flower.draw()
    bee.draw()
    screen.draw.text('score:'+ str(score), color="black", topleft=(10,10))

    if game_over:
        screen.fill("pink")
        screen.draw.rext("time is up, your score is:" +str(score), midtop=(WIDTH/2,10), fontsize = 40, color=('red'))
       

def place_flower():
    flower.x = randint(70, (WIDTH-70))
    flower.y = randint(70, (HEIGHT-70))

def time_up():
    global game_over
    game_over = True

def update():
    global score

    if keyboard.left:
        bee.x = bee.x - 2
    if keyboard.right:
        bee.x = bee.x + 2
    if keyboard.up:
        bee.y = bee.y - 2
    if keyboard.down:
        bee.y = bee.y + 2

    flower_collected = bee.colliderect(flower)

    if flower_collected:
        score = score + 10
        place_flower()





clock.schedule(time_up, 60)

pgzrun.go()