import textwrap

import pygame

# Tile Class
class tile :
    def __init__(self , x_pos , y_pos , bg_image, comp_assets) :
        self.x_pos = int ( x_pos )
        self.y_pos = int ( y_pos )
        self.tile_width = 40
        self.tile_height = 40
        self.bg_image = int ( bg_image )
        self.rect = pygame.Rect ( self.x_pos , self.y_pos , self.tile_width , self.tile_height )
        if self.bg_image == 0 :
            self.bg_image = comp_assets[0]["dirt_image"]
        elif self.bg_image == 1 :
            self.bg_image = comp_assets[0]["water_image"]

class decorations :
    def __init__(self, x_pos, y_pos, decor_image, comp_assets):
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.tile_width = 40
        self.tile_height = 40
        self.decor_image = int(decor_image)
        self.rect = pygame.Rect(self.x_pos, self.y_pos, self.tile_width, self.tile_height)
        if self.decor_image == 0:
            self.decor_image = comp_assets[0]["big_bush"]
# Character Class
class character :
    def __init__(self , x , y) :
        self.x = x
        self.y = y
        self.character_width = 40
        self.character_height = 40
        self.rect = pygame.Rect ( self.x , self.y , self.character_width , self.character_height )
        # More Characters ...
class player(character):
    def __init__(self, x, y, comp_assets,player_name=""):
        super().__init__(x, y)
        self.player_name = player_name
        self.character_img = comp_assets["player_image"]
class npc(character):
    def __init__(self, x, y, character_img, img_assets, dialogue_assets, player_name=""):
        super().__init__(x, y)
        self.character_img = int ( character_img )
        self.dialogue = dialogue_assets
        self.convo_index = 0
        # John Locke
        if self.character_img == 1 :
            self.character_img = img_assets["locke_image"]
        # George Washington
        elif self.character_img == 2 :
            self.character_img = img_assets["washington_image"]

# Text Class
def text(screen, npc, title_font, body_font, player_name):
    banner_rect = pygame.Rect ( 10 , 300 , 420 , 90 )
    # Inside of Banner BG
    convo_title_text = npc.dialogue[npc.convo_index][0]
    convo_body_text = npc.dialogue[npc.convo_index][1]

    convo_title_text = convo_title_text.replace("{player_name}", player_name)
    convo_body_text = convo_body_text.replace("{player_name}", player_name)

    title_text = title_font.render ( convo_title_text , True , (255 , 255 , 255),wraplength= 350 )
    body_text = body_font.render ( convo_body_text , True , (255 , 255 , 255),wraplength=350 )
    title_textRect = title_text.get_rect ( )
    title_textRect.center = (220 , 325)
    body_textRect = body_text.get_rect ( )
    body_textRect.center = (220 , 360)
    pygame.draw.rect ( screen , (30 , 30 , 30) , banner_rect )
    screen.blit ( title_text , title_textRect )
    screen.blit ( body_text , body_textRect )
    # return [title_text , title_textRect , body_text , body_textRect]