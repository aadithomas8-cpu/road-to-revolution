# /// script
# dependencies = [
#   "pygame-ce",
# ]
# ///


import pygame
import os

import menu
import loader
import game
import asyncio
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

async def main():
    pygame.init()
    os.chdir(BASE_DIR)
    asset_dict = await loader.asset_compactor( BASE_DIR / "assets.json")
    game_window = pygame.display.set_mode(asset_dict["window_settings"]["window_size"], pygame.RESIZABLE | pygame.SCALED)
    pygame.display.set_caption("Road to Revolution")
    while await menu.start_menu(game_window):
        player_name = await menu.name_loop(game_window)
        if not await game.Game_Loop(
            game_window,
            player_name,
            asset_dict,
            asset_dict["window_settings"]["window_size"][0],
            asset_dict["window_settings"]["window_size"][1],
        ):
            break
if __name__ == "__main__":
    asyncio.run(main())
