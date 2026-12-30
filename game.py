import pygame
import entities
import asyncio
import menu

def create_tile_list(tile_map, window_x, window_y, img_assets, level_ids):
    if not tile_map or not tile_map[0]:
        raise ValueError("A level tile_map must contain at least one tile")
    cols = len(tile_map[0])
    if any(len(row) != cols for row in tile_map):
        raise ValueError("Every row in a level tile_map must have the same number of tiles")

    rows = len(tile_map)
    return [
        [
            entities.tile(
                col * (window_x // cols),
                row * (window_y // rows),
                window_x,
                window_y,
                cols,
                rows,
                tile_map[row][col],
                img_assets,
                level_ids,
            )
            for col in range(cols)
        ]
        for row in range(rows)
    ]

def banner_display(screen, img_assets, tile_w_px, tile_h_px, font, scroll_val, year_val=0):
    banner_img_file = img_assets["banner_image"]
    scroll_banner = pygame.transform.scale(banner_img_file, (tile_w_px * 2, tile_h_px))
    year_banner = pygame.transform.flip(scroll_banner, True, False)
    scroll_img_file = img_assets["scroll_image"]
    scroll_formatted = pygame.transform.scale(
        scroll_img_file, (tile_w_px - 50, tile_h_px - 50)
    )
    scroll_value = font.render(f"{scroll_val}/7", True, (0, 0, 0))
    year_value = font.render(f"{year_val}", True, (0, 0, 0))
    screen.blit(scroll_banner, (tile_w_px * 3, 0))
    screen.blit(year_banner, (0, 0))
    screen.blit(scroll_formatted, (tile_w_px * 3 + 20, 10))
    screen.blit(scroll_value, (tile_w_px * 4, 10))
    screen.blit(year_value, (tile_w_px, 0))


def create_level_objects(object_map, tile_w_px, tile_h_px, level_ids, img_assets, text_assets, player_name):
    object_ids = {
        level_ids["locke"],
        level_ids["washington"],
        level_ids["william"],
        level_ids["attucks"],
        level_ids["wheatley"],
        level_ids["formal_washington"],
        level_ids["cornwallis"],
        level_ids["bunker_soldier"],
        level_ids["building"],
        level_ids["plant"],
        level_ids["banner"],
        level_ids["declaration_scrap"],
        level_ids["archery_hut"]
    }
    solid_ids = {
        level_ids["locke"],
        level_ids["washington"],
        level_ids["william"],
        level_ids["attucks"],
        level_ids["wheatley"],
        level_ids["formal_washington"],
        level_ids["cornwallis"],
        level_ids["bunker_soldier"],
        level_ids["building"],
        level_ids["archery_hut"],
        level_ids["banner"],
    }
    map_objects = []
    solid_positions = []
    locke_npc = None
    washington_npc = None
    william_npc = None
    attucks_npc = None
    wheatley_npc = None
    cornwallis_npc = None
    bunker_soldier_npc = None
    for row, object_row in enumerate(object_map):
        for col, object_id in enumerate(object_row):
            if object_id is None:
                continue
            if object_id not in object_ids:
                raise ValueError(f"Object ID {object_id} has no image mapping")

            x = col * tile_w_px
            y = row * tile_h_px
            image = entities.map_object_image(object_id, img_assets, level_ids)

            if object_id not in {
                level_ids["william"],
                level_ids["attucks"],
                level_ids["wheatley"],
                level_ids["cornwallis"],
                level_ids["bunker_soldier"],
                level_ids["locke"],
                level_ids["washington"],
                level_ids["banner"],
            }:
                map_objects.append((image, pygame.Rect(x,y,tile_w_px, tile_h_px)))
            if object_id in solid_ids: 
                if object_id != level_ids["banner"]:
                    solid_positions.append(pygame.Rect(x,y,tile_w_px,tile_h_px))     
                if object_id == level_ids["locke"]:
                    if locke_npc is not None:
                        raise ValueError("A level can contain only one Locke NPC")
                    locke_npc = entities.npc(
                        x,
                        y,
                        level_ids["locke"],
                        text_assets["John Locke"],
                        level_ids,
                        player_name,
                        img_assets,
                    )
                if object_id == level_ids["washington"]:
                    if washington_npc is not None:
                        raise ValueError("A level can contain only one Washington NPC")
                    washington_npc = entities.npc(
                        x,
                        y,
                        level_ids["washington"],
                        text_assets["George Washington"],
                        level_ids,
                        player_name,
                        img_assets,
                    )
                if object_id == level_ids["william"]:
                    if william_npc is not None:
                        raise ValueError("A level can contain only one William NPC")
                    william_npc = entities.npc(
                        x,
                        y,
                        level_ids["william"],
                        text_assets["William Franklin"],
                        level_ids,
                        player_name,
                        img_assets,
                    )
                if object_id == level_ids["attucks"]:
                    if attucks_npc is not None:
                        raise ValueError("A level can contain only one Attucks NPC")
                    attucks_npc = entities.npc(
                        x,
                        y,
                        level_ids["attucks"],
                        text_assets["Crispus Attucks"],
                        level_ids,
                        player_name,
                        img_assets,
                    )
                if object_id == level_ids["wheatley"]:
                    if wheatley_npc is not None:
                        raise ValueError("A level can contain only one Wheatley NPC")
                    wheatley_npc = entities.npc(
                        x,
                        y,
                        level_ids["wheatley"],
                        text_assets["Phillis Wheatley"],
                        level_ids,
                        player_name,
                        img_assets,
                    )
                if object_id == level_ids["cornwallis"]:
                    if cornwallis_npc is not None:
                        raise ValueError("A level can contain only one Cornwallis NPC")
                    cornwallis_npc = entities.npc(
                        x,
                        y,
                        level_ids["cornwallis"],
                        text_assets["Lord Cornwallis"],
                        level_ids,
                        player_name,
                        img_assets,
                    )
                if object_id == level_ids["bunker_soldier"]:
                    if bunker_soldier_npc is not None:
                        raise ValueError("A level can contain only one bunker soldier NPC")
                    bunker_soldier_npc = entities.npc(
                        x,
                        y,
                        level_ids["bunker_soldier"],
                        text_assets["Colonist Soldier"],
                        level_ids,
                        player_name,
                        img_assets,
                    )
                if object_id == level_ids["banner"]:
                    solid_positions.append(pygame.Rect(x, y, tile_w_px * 2, tile_h_px))


    return map_objects, solid_positions, locke_npc,washington_npc,william_npc,attucks_npc,wheatley_npc,cornwallis_npc,bunker_soldier_npc
async def Game_Loop(screen, player_name, comp_assets, window_x, window_y) :
    img_assets = comp_assets["img_assets"]
    text_assets = comp_assets["text_assets"]

    # Clock Setup
    clock = pygame.time.Clock ( )
    title_font = pygame.font.Font ( None , 20 )
    body_font = pygame.font.Font ( None , 17 )
    banner_font = pygame.font.Font ( None , 40 )
    level_maps = comp_assets["levels"]
    level_ids = level_maps["ids"]
    level_names = sorted(
        (name for name in level_maps if name != "ids"),
        key=lambda name: int(name.partition("_")[2]),
    )
    if not level_names:
        raise ValueError("level_maps must contain at least one level")
    current = 0
    current_level_name = level_names[current]
    current_level = level_maps[current_level_name]
    tile_map = current_level["tile_map"]
    tile_list = create_tile_list(tile_map, window_x, window_y, img_assets, level_ids)
    tile_w_px = window_x // len(tile_map[0])
    tile_h_px = window_y // len(tile_map)
    player_movement_speed = max(1, tile_w_px // 4)
    map_objects, solid_positions, locke_npc,washington_npc,william_npc,attucks_npc,wheatley_npc,cornwallis_npc,bunker_soldier_npc = create_level_objects(
        current_level.get("object_map", []),
        tile_w_px,
        tile_h_px,
        level_ids,
        img_assets,
        text_assets,
        player_name,
    )

    # Player Variables
    spawn_x = (len(tile_map[0]) // 2) * tile_w_px
    spawn_y = (len(tile_map) // 2) * tile_h_px
    current_player = entities.player( spawn_x, spawn_y , img_assets, player_name )

    player_up = False
    player_down = False
    player_left = False
    player_right = False
    in_convo = [False]

    #Music
    tracks = ["Music/Malcolm_Proud_-_Suite_in_G_Major_Z.662_IV._Ground_in_Gamut_(mp3.pm).ogg", "Music/shady-grov-486-01808122008.ogg", "Music/The British Grenadiers fife and drum.ogg", "Music/THE MARINES HYMN; YANKEE DOODLE - MILITARY BAND ENSEMBLE.ogg"]
    music_index = 0

    menu.play_track(tracks,music_index)
    running = True
    while running :
        events = pygame.event.get ( )
        in_convo = [False]
        # Clear Screen
        screen.fill ( (129 , 172 , 94) )
        # Player Position Changes
        player_rect = pygame.Rect(
            current_player.x,
            current_player.y,
            current_player.character_width,
            current_player.character_height,
        )
        if player_down:
            next_rect = player_rect.move(0, player_movement_speed)
            if any(next_rect.colliderect(rect) for rect in solid_positions):
                player_down = False
            else:
                player_rect = next_rect
                current_player.y = player_rect.y
        if player_up:
            next_rect = player_rect.move(0, -player_movement_speed)
            if any(next_rect.colliderect(rect) for rect in solid_positions):
                player_up = False
            else:
                player_rect = next_rect
                current_player.y = player_rect.y
        if player_left:
            next_rect = player_rect.move(-player_movement_speed, 0)
            if any(next_rect.colliderect(rect) for rect in solid_positions):
                player_left = False
            else:
                player_rect = next_rect
                current_player.x = player_rect.x
        if player_right:
            next_rect = player_rect.move(player_movement_speed, 0)
            if any(next_rect.colliderect(rect) for rect in solid_positions):
                player_right = False
            else:
                player_rect = next_rect
                current_player.x = player_rect.x
        if (
                    locke_npc is not None
                    and abs(locke_npc.x - current_player.x) <= tile_w_px
                    and abs(locke_npc.y - current_player.y) <= tile_w_px
                ):
                    in_convo[0] = True
                    in_convo.append ( "locke_npc" ) # type: ignore
        if (
                    washington_npc is not None
                    and abs(washington_npc.x - current_player.x) <= tile_w_px
                    and abs(washington_npc.y - current_player.y) <= tile_w_px
            ):
            in_convo[0] = True
            in_convo.append ( "washington_npc" ) # type: ignore
        if (
                    william_npc is not None
                    and abs(william_npc.x - current_player.x) <= tile_w_px
                    and abs(william_npc.y - current_player.y) <= tile_w_px
            ):
            in_convo[0] = True
            in_convo.append ( "william_npc" ) # type: ignore
        if (
                    attucks_npc is not None
                    and abs(attucks_npc.x - current_player.x) <= tile_w_px
                    and abs(attucks_npc.y - current_player.y) <= tile_w_px
            ):
            in_convo[0] = True
            in_convo.append ( "attucks_npc" ) # type: ignore
        if (
                    wheatley_npc is not None
                    and abs(wheatley_npc.x - current_player.x) <= tile_w_px
                    and abs(wheatley_npc.y - current_player.y) <= tile_w_px
            ):
            in_convo[0] = True
            in_convo.append ( "wheatley_npc" ) # type: ignore
        if (
                    cornwallis_npc is not None
                    and abs(cornwallis_npc.x - current_player.x) <= tile_w_px
                    and abs(cornwallis_npc.y - current_player.y) <= tile_w_px
            ):
            in_convo[0] = True
            in_convo.append ( "cornwallis_npc" ) # type: ignore
        if (
                    bunker_soldier_npc is not None
                    and abs(bunker_soldier_npc.x - current_player.x) <= tile_w_px
                    and abs(bunker_soldier_npc.y - current_player.y) <= tile_w_px
            ):
            in_convo[0] = True
            in_convo.append("bunker_soldier_npc")  # type: ignore
        object_map = current_level.get("object_map", [])
        scrap_id = level_ids.get("declaration_scrap")
        player_row = current_player.y // tile_h_px
        player_col = current_player.x // tile_w_px
        if (
            scrap_id is not None
            and 0 <= player_row < len(object_map)
            and 0 <= player_col < len(object_map[player_row])
            and object_map[player_row][player_col] == scrap_id
        ):
            object_map[player_row][player_col] = None
            print(current)
            current += 1
            if current < len(level_names):
                current_level_name = level_names[current]
                current_level = level_maps[current_level_name]
                tile_map = current_level["tile_map"]
                tile_list = create_tile_list(tile_map, window_x, window_y, img_assets, level_ids)
                tile_w_px = window_x // len(tile_map[0])
                tile_h_px = window_y // len(tile_map)
                player_movement_speed = max(1, tile_w_px // 4)
                map_objects, solid_positions, locke_npc,washington_npc,william_npc,attucks_npc,wheatley_npc,cornwallis_npc,bunker_soldier_npc = create_level_objects(
                        current_level.get("object_map", []),
                        tile_w_px,
                        tile_h_px,
                        level_ids,
                        img_assets,
                        text_assets,
                        player_name,
                    )
                current_player.x = (len(tile_map[0]) // 2) * tile_w_px
                current_player.y = (len(tile_map) // 2) * tile_h_px
                player_up = player_down = player_left = player_right = False
                in_convo = [False]
                music_index = (music_index + 1) % len(tracks)
                menu.play_track(tracks,music_index)
            elif current == len(level_names):
                return await menu.end_game(screen)
                
        # Event Loop
        for event in events :

            # Key Events

            # Key Press
            if event.type == pygame.KEYDOWN :

                # Player Directions

                # Up
                if event.key == pygame.K_UP or event.key == pygame.K_w :
                    player_up = True

                # Down
                if event.key == pygame.K_DOWN or event.key == pygame.K_s :
                    player_down = True
                # Left
                if event.key == pygame.K_LEFT or event.key == pygame.K_a :
                    player_left = True
                # Right
                if event.key == pygame.K_RIGHT or event.key == pygame.K_d :
                    player_right = True

                # Conversation Commands

                # Continue Conversation
                if event.key == pygame.K_SPACE:
                    if len(in_convo) > 1 and in_convo[1] == "locke_npc" and locke_npc is not None:
                        if len ( locke_npc.dialogue ) - 1 > locke_npc.convo_index :
                            locke_npc.convo_index += 1
                        else :
                            in_convo = [False]
                            locke_npc.convo_index = 0
                    elif len(in_convo) > 1 and in_convo[1] == "washington_npc" and washington_npc is not None:
                        if len ( washington_npc.dialogue ) - 1 > washington_npc.convo_index :
                            washington_npc.convo_index += 1
                        else :
                            in_convo = [False]
                            washington_npc.convo_index = 0
                    elif len(in_convo) > 1 and in_convo[1] == "william_npc" and william_npc is not None:
                        if len ( william_npc.dialogue ) - 1 > william_npc.convo_index :
                            william_npc.convo_index += 1
                        else :
                            in_convo = [False]
                            william_npc.convo_index = 0
                    elif len(in_convo) > 1 and in_convo[1] == "attucks_npc" and attucks_npc is not None:
                        if len ( attucks_npc.dialogue ) - 1 > attucks_npc.convo_index :
                            attucks_npc.convo_index += 1
                        else :
                            in_convo = [False]
                            attucks_npc.convo_index = 0
                    elif len(in_convo) > 1 and in_convo[1] == "wheatley_npc" and wheatley_npc is not None:
                        if len(wheatley_npc.dialogue) - 1 > wheatley_npc.convo_index:
                            wheatley_npc.convo_index += 1
                        else:
                            in_convo = [False]
                            wheatley_npc.convo_index = 0
                    elif len(in_convo) > 1 and in_convo[1] == "cornwallis_npc" and cornwallis_npc is not None:
                        if len(cornwallis_npc.dialogue) - 1 > cornwallis_npc.convo_index:
                            cornwallis_npc.convo_index += 1
                        else:
                            in_convo = [False]
                            cornwallis_npc.convo_index = 0
                    elif len(in_convo) > 1 and in_convo[1] == "bunker_soldier_npc" and bunker_soldier_npc is not None:
                        if len(bunker_soldier_npc.dialogue) - 1 > bunker_soldier_npc.convo_index:
                            bunker_soldier_npc.convo_index += 1
                        else:
                            in_convo = [False]
                            bunker_soldier_npc.convo_index = 0

            # Key Release
            elif event.type == pygame.KEYUP :

                # Player Directions

                # Up
                if event.key == pygame.K_UP or event.key == pygame.K_w :
                    player_up = False
                # Down
                if event.key == pygame.K_DOWN or event.key == pygame.K_s :
                    player_down = False
                # Left
                if event.key == pygame.K_LEFT or event.key == pygame.K_a :
                    player_left = False
                # Right
                if event.key == pygame.K_RIGHT or event.key == pygame.K_d :
                    player_right = False

            # Mouse Events

            # Mouse Down

            # General Tile Presses
            #for n in range ( 0 , len ( tile_list ) ) :
            #    for b in range ( 0 , len ( tile_list[n] ) ) :
            #        if tile_list[n][b].rect.collidepoint ( mouse_coords ) == True :
            #            print ( f"Collision detected at grid ({b}, {n})" )

            if event.type == pygame.QUIT :
                running = False
        
        # Player Motion Guardrails
        # Leaving Screen From Left Side
        if current_player.x < 0 :
            current_player.x = 0
        #Leaving Screen From Right Side
        if current_player.x > window_x - tile_w_px :
            current_player.x = window_x - tile_w_px
        # Leaving Screen From Top
        if current_player.y < 0 :
            current_player.y = 0
        # Leaving Screen From Bottom
        if current_player.y > window_y - tile_h_px :
            current_player.y = window_y - tile_h_px
        current_player.rect.topleft = (current_player.x, current_player.y)

        # Drawing Images

        # Background Tiles
        for y in range ( 0 , len ( tile_list ) ) :
            for x in range ( 0 , len ( tile_list[y] ) ) :
                screen.blit ( tile_list[y][x].bg_image ,
                                   (tile_list[y][x].x_pos , tile_list[y][x].y_pos ) )
        # Decorations
        # NPC's and Characters
        screen.blit ( current_player.character_img , (current_player.x , current_player.y) )
        for object_data  in map_objects:
            screen.blit(object_data[0], object_data[1])
        if locke_npc is not None and locke_npc.character_img is not None:
            screen.blit(locke_npc.character_img, (locke_npc.x, locke_npc.y))
        if washington_npc is not None and washington_npc.character_img is not None:
            screen.blit(washington_npc.character_img,(washington_npc.x, washington_npc.y))
        if william_npc is not None and william_npc.character_img is not None:
            screen.blit(william_npc.character_img, (william_npc.x, william_npc.y))
        if attucks_npc is not None and attucks_npc.character_img is not None:
            screen.blit(attucks_npc.character_img, (attucks_npc.x, attucks_npc.y))
        if wheatley_npc is not None and wheatley_npc.character_img is not None:
            screen.blit(wheatley_npc.character_img, (wheatley_npc.x, wheatley_npc.y))
        if cornwallis_npc is not None and cornwallis_npc.character_img is not None:
            screen.blit(cornwallis_npc.character_img, (cornwallis_npc.x, cornwallis_npc.y))
        if bunker_soldier_npc is not None and bunker_soldier_npc.character_img is not None:
            screen.blit(bunker_soldier_npc.character_img, (bunker_soldier_npc.x, bunker_soldier_npc.y))
        banner_display(
            screen,
            img_assets,
            tile_w_px,
            tile_h_px,
            banner_font,
            current + 1,
            current_level["year_value"],
        )
        # Conversation Banner
        if in_convo[0] == True :
            if in_convo[1] == "locke_npc":
                entities.text( screen, locke_npc, title_font, body_font, current_player.player_name, current_player.rect)
            elif in_convo[1] == "washington_npc":
                entities.text( screen, washington_npc, title_font, body_font, current_player.player_name, current_player.rect)
            elif in_convo[1] == "william_npc":
                entities.text( screen, william_npc, title_font, body_font, current_player.player_name, current_player.rect)
            elif in_convo[1] == "attucks_npc":
                entities.text( screen, attucks_npc, title_font, body_font, current_player.player_name, current_player.rect)
            elif in_convo[1] == "wheatley_npc":
                entities.text( screen, wheatley_npc, title_font, body_font, current_player.player_name, current_player.rect)
            elif in_convo[1] == "cornwallis_npc":
                entities.text( screen, cornwallis_npc, title_font, body_font, current_player.player_name, current_player.rect)
            elif in_convo[1] == "bunker_soldier_npc":
                entities.text(screen, bunker_soldier_npc, title_font, body_font, current_player.player_name, current_player.rect)
        pygame.display.flip ( )
        clock.tick ( 20 )
        await asyncio.sleep(0)
    return False
