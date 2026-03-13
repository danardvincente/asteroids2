import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player



def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    # Creates a new Clock object that can be used to track an amount of time.
    delta_clock = pygame.time.Clock()
    dt = 0
    
    """ Create (2) new empty groups, and add the Player class to each group. 
        The Group class is a container that holds and manages multiple game objects.
        We can organize our objects into various groups to track them more easily.
    """
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    # Adds ALL future instances of the Player class two each group.
    Player.containers = (updatable, drawable) 


    # Create and position player object at center of screen
    players_x_pos = SCREEN_WIDTH / 2
    players_y_pos = SCREEN_HEIGHT / 2

    the_player = Player(players_x_pos, players_y_pos) # gets added to updatable, drawable

    game_on = True

    while game_on:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        #the_player.draw(screen)
        for can_draw in drawable:
            can_draw.draw(screen)

        pygame.display.flip()
        
        """ The .tick() will pause the game loop until 1/60th of a second has passed. 
            also returns the amount of time that has passed since the last time it was called: the delta time.
        """
        the_delta_time = delta_clock.tick(60)
        dt = the_delta_time / 1000  # converts dt from milliseconds to seconds
        
        #the_player.update(dt)
        updatable.update(dt)




if __name__ == "__main__":
    main()
