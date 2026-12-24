import pygame
import sys
import settings
import entities
def Game_Loop(screen, player_name, comp_assets) :

    # Clock Setup
    clock = pygame.time.Clock ( )
    title_font = pygame.font.Font ( None , 20 )
    body_font = pygame.font.Font ( None , 17 )
    # Tile List Creation 
    tile_list = []

    for y in range ( 0 , settings.map_size[1] , 40 ) :
        temp_list = []
        for x in range ( 0 , settings.map_size[0] , 40 ) :
            current_tile = entities.tile( x , y , 0, comp_assets)
            temp_list.append(current_tile)
        tile_list.append(temp_list)

    # Player Variables
    current_player = entities.player( 40 * 6 , 40 * 6 , comp_assets[0], player_name )
    print ( current_player.x , current_player.y )
    camera_x = current_player.x - 200
    camera_y = current_player.y - 200

    player_up = False
    player_down = False
    player_left = False
    player_right = False

    # NPC Loading

    locke_npc = entities.npc( 0 , 40 , 1, comp_assets[0], comp_assets[1])

    in_convo = [False]
    running = True
    while running :
        events = pygame.event.get ( )
        in_convo = [False]
        # Clear Screen
        screen.fill ( (129 , 172 , 94) )
        # Player Position Changes
        if player_down :
            if (current_player.y + 40 , current_player.x) == (locke_npc.y , locke_npc.x) :
                player_down = False
            else :
                player_down = True
        if player_up :
            if (current_player.y - 40 , current_player.x) == (locke_npc.y , locke_npc.x) :
                player_up = False
            else :
                player_up = True
        if player_left :
            if (current_player.y , current_player.x - 40) == (locke_npc.y , locke_npc.x) :
                player_left = False
            else :
                player_left = True
        if player_right :
            if (current_player.y , current_player.x + 40) == (locke_npc.y , locke_npc.x) :
                player_right = False
            else :
                player_right = True
        if player_up :
            current_player.y -= 40
        if player_down :
            current_player.y += 40
        if player_left :
            current_player.x -= 40
        if player_right :
            current_player.x += 40
        # Event Loop
        for event in events :

            # Key Events

            # Key Press
            if event.type == pygame.KEYDOWN :

                # Player Directions

                # Up
                if event.key == pygame.K_UP or event.key == pygame.K_w :
                    if (current_player.y - 40 , current_player.x) == (locke_npc.y , locke_npc.x) :
                        player_up = False
                    else :
                        player_up = True

                # Down
                if event.key == pygame.K_DOWN or event.key == pygame.K_s :
                    if (current_player.y + 40 , current_player.x) == (locke_npc.y , locke_npc.x) :
                        player_down = False
                    else :
                        player_down = True
                # Left
                if event.key == pygame.K_LEFT or event.key == pygame.K_a :
                    if (current_player.y , current_player.x - 40) == (locke_npc.y , locke_npc.x) :
                        player_left = False
                    else :
                        player_left = True
                # Right
                if event.key == pygame.K_RIGHT or event.key == pygame.K_d :
                    if (current_player.y , current_player.x + 40) == (locke_npc.y , locke_npc.x) :
                        player_right = False
                    else :
                        player_right = True

                # Conversation Commands

                # Continue Conversation
                if event.key == pygame.K_SPACE :
                    if len ( locke_npc.dialogue ) - 1 > locke_npc.convo_index :
                        locke_npc.convo_index += 1
                    else :
                        in_convo = [False]
                        locke_npc.convo_index = 0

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
        if abs ( locke_npc.x - current_player.x ) <= 40 and abs ( locke_npc.y - current_player.y ) <= 40 :
            in_convo[0] = True
            in_convo.append ( locke_npc )
        # Player Motion Guardrails
        # Leaving Screen From Left Side
        if current_player.x < 0 :
            current_player.x = 0
        #Leaving Screen From Right Side
        if current_player.x > settings.map_size[0] - 40 :
            current_player.x = settings.map_size[0] - 40
        # Leaving Screen From Top
        if current_player.y < 0 :
            current_player.y = 0
        # Leaving Screen From Bottom
        if current_player.y > settings.map_size[1] - 40 :
            current_player.y = settings.map_size[1] - 40
        camera_x = current_player.x - 200
        camera_y = current_player.y - 200
        #print(camera_x, camera_y)
        # Drawing Images

        # Background Tiles
        for y in range ( 0 , len ( tile_list ) ) :
            for x in range ( 0 , len ( tile_list[y] ) ) :
                screen.blit ( tile_list[y][x].bg_image ,
                                   (tile_list[y][x].x_pos - camera_x , tile_list[y][x].y_pos - camera_y) )

        # NPC's and Characters
        screen.blit ( current_player.character_img , (current_player.x - camera_x , current_player.y - camera_y) )
        screen.blit ( locke_npc.character_img , (locke_npc.x - camera_x , locke_npc.y - camera_y) )
        # Conversation Banner
        if in_convo[0] == True :

            entities.text( screen, locke_npc, title_font, body_font, current_player.player_name)
        pygame.display.flip ( )
        pygame.time.delay ( 125 )
        clock.tick ( 20 )
        print ( in_convo )
    pygame.quit ( )
    sys.exit()
