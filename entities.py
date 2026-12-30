
import pygame

# Tile Class
class tile :
    def __init__(self, x_pos, y_pos,window_x , window_y , tile_x , tile_y ,  bg_image, comp_assets, level_ids) :
        self.x_pos = int ( x_pos )
        self.y_pos = int ( y_pos )
        self.tile_width = window_x // tile_x
        self.tile_height = window_y // tile_y
        tile_id = int(bg_image)

        image_keys = {
            level_ids["ground"]: "dirt_image",
            level_ids["water"]: "water_image",
            level_ids["lava"]: "lava_image",
        }
        if tile_id not in image_keys:
            raise ValueError(f"Tile ID {tile_id} has no image mapping")
        self.bg_image = comp_assets[image_keys[tile_id]]

def map_object_image(object_id, comp_assets, level_ids):
    image_keys = {
        level_ids["locke"]: "locke_image",
        level_ids["washington"]: "washington_image",
        level_ids["william"]: "william_image",
        level_ids["attucks"]: "attucks_image",
        level_ids["wheatley"]: "wheatley_image",
        level_ids["formal_washington"]: "formal_washington_image",
        level_ids["cornwallis"]: "cornwallis_image",
        level_ids["bunker_soldier"]: "bunker_soldier_image",
        level_ids["building"]: "church_image",
        level_ids["archery_hut"]: "archery_hut_image",
        level_ids["plant"]: "plant_image",
        level_ids["declaration_scrap"]: "scrap_image",
        level_ids["banner"] : "banner_image"
    }
    if object_id not in image_keys:
        raise ValueError(f"Object ID {object_id} has no image mapping")
    return comp_assets[image_keys[object_id]]

class decorations :
    def __init__(self, x_pos, y_pos, decor_image, comp_assets, level_ids):
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.tile_width = 40
        self.tile_height = 40
        decor_id = int(decor_image)
        self.rect = pygame.Rect(self.x_pos, self.y_pos, self.tile_width, self.tile_height)
        decoration_ids = {
            level_ids["building"],
            level_ids["plant"],
            level_ids["declaration_scrap"],
            level_ids["banner"]
        }
        if decor_id not in decoration_ids:
            raise ValueError(f"Decoration ID {decor_id} has no image mapping")
        self.decor_image = map_object_image(decor_id, comp_assets, level_ids)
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
    def __init__(self, x, y, npc_img, dialogue_assets, level_ids, player_name="", comp_assets=None):
        super().__init__(x, y)
        npc_id = int(npc_img)
        image_keys = {
            level_ids["locke"]: "locke_image",
            level_ids["washington"]: "washington_image",
            level_ids["william"]: "william_image",
            level_ids["attucks"]: "attucks_image",
            level_ids["wheatley"]: "wheatley_image",
            level_ids["cornwallis"]: "cornwallis_image",
            level_ids["bunker_soldier"]: "bunker_soldier_image",
        }
        if npc_id not in image_keys:
            raise ValueError(f"Object ID {npc_id} has no image mapping")
        self.npc_img =  image_keys[npc_id]
        self.character_img = comp_assets[self.npc_img] if comp_assets is not None else None
        self.dialogue = dialogue_assets
        self.convo_index = 0
        self.player_name = player_name

# Text Class
def text(screen, npc, title_font, body_font, player_name, player_rect):
    banner_rect = pygame.Rect ( 10 , 300 , 420 , 90 )
    if banner_rect.colliderect(player_rect):
        banner_rect.top = 10

    # Inside of Banner BG
    convo_title_text = npc.dialogue[npc.convo_index]["speaker"]
    convo_body_text = npc.dialogue[npc.convo_index]["text"]

    convo_title_text = convo_title_text.replace("{player_name}", player_name)
    convo_body_text = convo_body_text.replace("{player_name}", player_name)

    title_text = title_font.render ( convo_title_text , True , (255 , 255 , 255),wraplength= 350 )
    body_text = body_font.render ( convo_body_text , True , (255 , 255 , 255),wraplength=350 )
    title_textRect = title_text.get_rect ( )
    title_textRect.center = (banner_rect.centerx, banner_rect.top + 25)
    body_textRect = body_text.get_rect ( )
    body_textRect.center = (banner_rect.centerx, banner_rect.top + 60)
    pygame.draw.rect ( screen , (30 , 30 , 30) , banner_rect )
    screen.blit ( title_text , title_textRect )
    screen.blit ( body_text , body_textRect )