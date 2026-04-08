import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS, LINE_WIDTH
from logger import log_state
from player import Player


def main():
    print("Starting Asteroids with pygame version: 2.6")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    #initialise pygame
    pygame.init()
    #set the screen size
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    #create infinite game loop
    while True:
        log_state()
        for event in pygame.event.get():
            #make the windows X close the game
            if event.type == pygame.QUIT:
                return

        player.update(dt)
        
        #create a black screen
        screen.fill("black")
        dt = clock.tick(60) / 1000
#        print(dt)
        #draw triangle
        player.draw(screen)

        pygame.display.flip()

if __name__ == "__main__":
    main()
