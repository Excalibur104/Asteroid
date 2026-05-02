import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player


def main():
    pygame.init() 
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    clock = pygame.time.Clock()
    dt = 0

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()

        for event in pygame.event.get(): #pygame.event.get(): returns all events since the last call
            if event.type == pygame.QUIT: #event.type == pygame.QUIT: triggered when the window is closed.
                return #exits the function when closing the game

        screen.fill("black") #fill screen with black "Background colour"

        player.update(dt)
        player.draw(screen) # draws player model

        pygame.display.flip() #refresh screen

        dt = clock.tick(60) /1000 #limits game fps to 60fps and converts time to seconds



    

   

if __name__ == "__main__":
    main()
