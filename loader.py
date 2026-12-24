import pygame

import json
def image_format(filename , x , y , width , height) :
        formatted_img = pygame.image.load ( str ( filename ) ).convert_alpha ( )
        formatted_img = formatted_img.subsurface ( (x , y , width , height) )
        formatted_img = pygame.transform.scale ( formatted_img , (40 , 40) )
        return formatted_img
def asset_compactor(assets):
    width = 26
    with open(assets, "r", encoding="utf-8" ) as file:
        data = json.load(file)
    comp_images = {}
    for a in data["img_assets"]:
        comp_images[a] = image_format(data["img_assets"][a][0],
                                data["img_assets"][a][1],
                                data["img_assets"][a][2],
                                data["img_assets"][a][3],
                                data["img_assets"][a][4])
    wrapped_text = []
    for b in range(0,len(data["text_assets"]["lines"])):
        wrapped_text.append((data["text_assets"]["lines"][b]["speaker"] , data["text_assets"]["lines"][b]["text"]))
    return [comp_images, wrapped_text]