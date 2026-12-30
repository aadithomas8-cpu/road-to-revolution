import asyncio
import pygame
import json
import warnings

def play_track(tracks, index, fade_ms=500):
        pygame.mixer.music.load(tracks[index])
        pygame.mixer.music.play(loops=-1, fade_ms=fade_ms)

def image_format(filename, x, y, width, height, tile_width, tile_height):
    raw_image = pygame.image.load(str(filename))
    crop_rect = pygame.Rect(x, y, width, height)
    try:
        cropped_image = raw_image.subsurface(crop_rect)
    except ValueError as error:
        raise ValueError(
            f"Image crop {crop_rect} exceeds {filename!s} bounds {raw_image.get_size()}"
        ) from error
    return pygame.transform.scale(cropped_image,(tile_width, tile_height))


async def asset_compactor(assets):
    assets = str(assets)
    with open(assets, "r", encoding="utf-8") as file:
        data = json.load(file)

    def text_compactor(data):
        text_assets = data.get("text_assets", {})
        return {
            "John Locke": text_assets["john_locke_intro"],
            "George Washington": text_assets["washington_dialogue"],
            "William Franklin": text_assets["franklin_dialogue"],
            "William": text_assets["franklin_dialogue"],
            "Crispus Attucks": text_assets["attucks_dialogue"],
            "Phillis Wheatley": text_assets["wheatley_dialogue"],
            "Lord Cornwallis": text_assets["cornwallis_dialogue"],
            "Colonist Soldier": text_assets["bunker_soldier_dialogue"],
        }

    window_width, window_height = data["window_settings"]["window_size"]
    cols, rows = data["window_settings"]["tile_count"]
    tile_width = window_width // cols
    tile_height = window_height // rows
    images = {}
    for key, value in data["img_assets"].items():
        if not isinstance(value, list) or len(value) != 5:
            raise TypeError(f"Invalid image asset '{key}': expected 5 values")

        filename, x, y, width, height = value
        if filename is None:
            raise ValueError(f"Missing filename for image asset '{key}'")
        if key == "banner_image":
            images[key] = image_format(
                filename, x, y, width, height, tile_width*3, tile_height
            )
        else:
            images[key] = image_format(
                filename, x, y, width, height, tile_width, tile_height
            )
        await asyncio.sleep(0)
    dialogues = text_compactor(data)
    if pygame.display.get_surface() is not None:
        images = {key: image.convert_alpha() for key, image in images.items()}

    data["img_assets"] = images
    data["text_assets"] = dialogues
    return data