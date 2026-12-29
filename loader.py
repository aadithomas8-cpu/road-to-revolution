import asyncio
import pygame
import json
import warnings

def image_format(filename, x, y, width, height, tile_width, tile_height):
    raw_image = pygame.image.load(str(filename))
    crop_rect = pygame.Rect(x, y, width, height)
    image_rect = raw_image.get_rect()
    if crop_rect.x < 0 or crop_rect.y < 0 or crop_rect.width <= 0 or crop_rect.height <= 0:
        raise ValueError(f"Invalid crop rectangle {crop_rect} for image {filename}")
    clipped_rect = crop_rect.clip(image_rect)
    if clipped_rect.size != crop_rect.size:
        warnings.warn(
            f"Crop rectangle {crop_rect} exceeds image {filename} bounds {image_rect}; "
            f"using {clipped_rect}",
            RuntimeWarning,
            stacklevel=2,
        )
    if clipped_rect.width == 0 or clipped_rect.height == 0:
        raise ValueError(f"Crop rectangle {crop_rect} does not overlap image {filename}")
    cropped_image = raw_image.subsurface(clipped_rect)
    return pygame.transform.scale(cropped_image, (tile_width, tile_height))


async def asset_compactor(assets):
    assets = str(assets)
    with open(assets, "r", encoding="utf-8") as file:
        data = json.load(file)

    def text_compactor(data):
        text_assets = data.get("text_assets", {})
        return {
            "John Locke": text_assets["john_locke_intro"],
            "George Washington": text_assets["washington_dialogue"],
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