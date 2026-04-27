#learning pygame
#"""
import sys, pygame
pygame.init()

size = width, height = 1920, 1080
speed = [2, 2]
black = 0, 0, 0

screen = pygame.display.set_mode(size)

ball = pygame.image.load("intro_ball.gif")
ballrect = ball.get_rect()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: sys.exit
    
    ballrect = ballrect.move(speed)
    if ballrect.left < 0 or ballrect.right > width:
        speed[0] = -speed[0]
        ball = pygame.transform.scale(ball, (ball.get_width()* 0.9, ball.get_height() * 0.9))
        ballrect.scale_by(0.9, 0.9)
    if ballrect.top < 0 or ballrect.bottom > height:
        speed[1] = -speed[1]
        ball = pygame.transform.scale(ball, (ball.get_width()* 0.9, ball.get_height() * 0.9))
        ballrect.scale_by(0.9, 0.9)

    screen.fill(black)
    screen.blit(ball, ballrect)
    pygame.display.flip()
#"""
    