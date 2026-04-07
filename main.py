import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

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

    #creatre infinite game loop
    while True:
        log_state()
        for event in pygame.event.get():
            #make the windows X close the game
            if event.type == pygame.QUIT:
                return
        #create a black screen
        screen.fill("black")
        dt = clock.tick(60) / 1000
        print(dt)
        pygame.display.flip()

if __name__ == "__main__":
    main()
