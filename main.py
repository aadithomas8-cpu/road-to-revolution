

import pygame
import settings


import menu
import loader
import game

def main():
    pygame.init()
    game_window = pygame.display.set_mode(settings.window_size,pygame.RESIZABLE | pygame.SCALED)
    pygame.display.set_caption("Road to Revolution")
    title_font = pygame.font.Font ( None , 20 )
    body_font = pygame.font.Font ( None , 17 )
    menu.start_menu(game_window)
    player_name = menu.name_loop(game_window)
    asset_dict = loader.asset_compactor( "assets.json")
    game.Game_Loop(game_window, player_name, asset_dict)
if __name__ == "__main__":
    main()
