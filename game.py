import pygame
import entities
import asyncio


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


def create_level_objects(object_map, tile_w_px, tile_h_px, level_ids, img_assets, text_assets, player_name):
    object_ids = {
        level_ids["locke"],
        level_ids["washington"],
        level_ids["building"],
        level_ids["plant"],
        level_ids["declaration_scrap"],
    }
    solid_ids = {
        level_ids["locke"],
        level_ids["washington"],
        level_ids["building"],
    }
    locke_id = level_ids["locke"]
    washington_id = level_ids["washington"]
    map_objects = []
    solid_positions = []
    locke_npc = None
    washington_npc = None
    for row, object_row in enumerate(object_map):
        for col, object_id in enumerate(object_row):
            if object_id is None:
                continue
            if object_id not in object_ids:
                raise ValueError(f"Object ID {object_id} has no image mapping")

            x = col * tile_w_px
            y = row * tile_h_px
            image = entities.map_object_image(object_id, img_assets, level_ids)
            map_objects.append((object_id, x, y, image))
            if object_id in solid_ids:
                solid_positions.append((x, y))
            if object_id == locke_id:
                if locke_npc is not None:
                    raise ValueError("A level can contain only one Locke NPC")
                locke_npc = entities.npc(
                    x,
                    y,
                    image,
                    text_assets["John Locke"],
                    player_name,
                )
            if object_id == washington_id:
                if washington_npc is not None:
                    raise ValueError("A level can contain only one Washington NPC")
                washington_npc = entities.npc(
                    x,
                    y,
                    image,
                    text_assets["George Washington"],
                    player_name,
                )


    return map_objects, solid_positions, locke_npc, washington_npc


async def Game_Loop(screen, player_name, comp_assets, window_x, window_y, tile_width, tile_height) :
    img_assets = comp_assets["img_assets"]
    text_assets = comp_assets["text_assets"]

    # Clock Setup
    clock = pygame.time.Clock ( )
    title_font = pygame.font.Font ( None , 20 )
    body_font = pygame.font.Font ( None , 17 )
    level_maps = comp_assets["levels"]
    level_ids = level_maps["ids"]
    level_names = [name for name in level_maps if name != "ids"]
    if not level_names:
        raise ValueError("level_maps must contain at least one level")

    current_level_index = 0
    current_level_name = level_names[current_level_index]
    current_level = level_maps[current_level_name]
    tile_map = current_level["tile_map"]
    tile_list = create_tile_list(tile_map, window_x, window_y, img_assets, level_ids)
    tile_w_px = window_x // len(tile_map[0])
    tile_h_px = window_y // len(tile_map)
    player_movement_speed = tile_w_px
    map_objects, object_list, locke_npc, washington_npc = create_level_objects(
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

    running = True
    while running :
        events = pygame.event.get ( )
        in_convo = [False]
        # Clear Screen
        screen.fill ( (129 , 172 , 94) )
        # Player Position Changes
        if player_down and ( current_player.x, current_player.y + player_movement_speed ) in object_list:
            player_down = False
        if player_up  and (current_player.x, current_player.y - player_movement_speed  ) in object_list:
            player_up = False
        if player_left and (current_player.x - player_movement_speed, current_player.y) in object_list:
            player_left = False

        if player_right and (current_player.x + player_movement_speed, current_player.y) in object_list:
            player_right = False
        if player_up :
            current_player.y -= player_movement_speed
        if player_down :
            current_player.y += player_movement_speed
        if player_left :
            current_player.x -= player_movement_speed
        if player_right :
            current_player.x += player_movement_speed
        if (
                    locke_npc is not None
                    and abs(locke_npc.x - current_player.x) <= player_movement_speed
                    and abs(locke_npc.y - current_player.y) <= player_movement_speed
                ):
                    in_convo[0] = True
                    in_convo.append ( "locke_npc" ) # type: ignore
        if (
                    washington_npc is not None
                    and abs(washington_npc.x - current_player.x) <= player_movement_speed
                    and abs(washington_npc.y - current_player.y) <= player_movement_speed
            ):
            in_convo[0] = True
            in_convo.append ( "washington_npc" ) # type: ignore
        object_map = current_level.get("object_map", [])
        scrap_id = level_ids.get("declaration_scrap")
        player_row = current_player.y // tile_h_px
        player_col = current_player.x // tile_w_px
        if (
            scrap_id is not None
            and 0 <= player_row < len(object_map)
            and 0 <= player_col < len(object_map[player_row])
            and object_map[player_row][player_col] == scrap_id
            and current_level_index + 1 < len(level_names)
        ):
            object_map[player_row][player_col] = None
            current_level_index += 1
            current_level_name = level_names[current_level_index]
            current_level = level_maps[current_level_name]
            tile_map = current_level["tile_map"]
            tile_list = create_tile_list(tile_map, window_x, window_y, img_assets, level_ids)
            tile_w_px = window_x // len(tile_map[0])
            tile_h_px = window_y // len(tile_map)
            player_movement_speed = tile_w_px
            map_objects, object_list, locke_npc, washington_npc = create_level_objects(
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
        if current_player.x > window_x - player_movement_speed :
            current_player.x = window_x - player_movement_speed
        # Leaving Screen From Top
        if current_player.y < 0 :
            current_player.y = 0
        # Leaving Screen From Bottom
        if current_player.y > window_y - player_movement_speed :
            current_player.y = window_y - player_movement_speed

        # Drawing Images

        # Background Tiles
        for y in range ( 0 , len ( tile_list ) ) :
            for x in range ( 0 , len ( tile_list[y] ) ) :
                screen.blit ( tile_list[y][x].bg_image ,
                                   (tile_list[y][x].x_pos , tile_list[y][x].y_pos ) )
        # Decorations
        # NPC's and Characters
        screen.blit ( current_player.character_img , (current_player.x , current_player.y) )
        for _, object_x, object_y, object_image in map_objects:
            screen.blit(object_image, (object_x, object_y))
        # Conversation Banner
        if in_convo[0] == True :
            if in_convo[1] == "locke_npc":
                entities.text( screen, locke_npc, title_font, body_font, current_player.player_name)
            elif in_convo[1] == "washington_npc":
                entities.text( screen, washington_npc, title_font, body_font, current_player.player_name)
        pygame.display.flip ( )
        clock.tick ( 20 )
        await asyncio.sleep(0)
