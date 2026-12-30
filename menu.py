import pygame
import asyncio


def play_track(tracks, index, fade_ms=500):
        pygame.mixer.music.load(tracks[index])
        pygame.mixer.music.play(loops=-1, fade_ms=fade_ms)

def quit_game(screen):
    title_font = pygame.font.Font(None, 36)
    message_font = pygame.font.Font(None, 24)
    screen.fill((0, 0, 0))
    title = title_font.render("Thanks for playing!", True, (255, 255, 255))
    message = message_font.render(
        "You can close this browser tab.", True, (255, 255, 255)
    )
    screen.blit(title, title.get_rect(center=(200, 150)))
    screen.blit(message, message.get_rect(center=(200, 210)))
    pygame.display.flip()


async def end_game(screen):
    title_font = pygame.font.Font(None, 36)
    message_font = pygame.font.Font(None, 24)
    button_font = pygame.font.Font(None, 28)
    menu_rect = pygame.Rect(105, 250, 190, 50)
    track = ["Music/Brian_Gulland_-_Country_Gardens_(mp3.pm).ogg"]
    play_track(track, 0)
    while True:
        events = pygame.event.get ( )
        for event in events :
            if event.type == pygame.QUIT :
                return False
            if event.type in (pygame.MOUSEBUTTONDOWN, pygame.FINGERDOWN):
                if event.type == pygame.MOUSEBUTTONDOWN:
                    position = event.pos
                else:
                    position = (
                        int(event.x * screen.get_width()),
                        int(event.y * screen.get_height()),
                    )
                if menu_rect.collidepoint(position):
                    return True
    
        screen.fill((0, 0, 0))
        title = title_font.render("Congratulations!", True, (255, 255, 255))
        message = message_font.render(
            "You collected every Declaration piece.", True, (255, 255, 255)
        )
        button = button_font.render("Back to Menu", True, (255, 255, 255))
        screen.blit(title, title.get_rect(center=(200, 100)))
        screen.blit(message, message.get_rect(center=(200, 170)))
        pygame.draw.rect(screen, (106, 90, 205), menu_rect)
        screen.blit(button, button.get_rect(center=menu_rect.center))
        pygame.display.flip ( )
        await asyncio.sleep(0)
async def start_menu(screen) :
    title_font = pygame.font.Font(None, 36)
    button_font = pygame.font.Font(None, 28)
    play_rect = pygame.Rect(130, 140, 140, 50)
    quit_rect = pygame.Rect(130, 230, 140, 50)
    track = ["Music/Brian_Gulland_-_Country_Gardens_(mp3.pm).ogg"]
    play_track(track, 0)
    while True:
        events = pygame.event.get ( )
        for event in events :
            if event.type == pygame.QUIT :
                return False
            if event.type in (pygame.MOUSEBUTTONDOWN, pygame.FINGERDOWN):
                if event.type == pygame.MOUSEBUTTONDOWN:
                    position = event.pos
                else:
                    position = (
                        int(event.x * screen.get_width()),
                        int(event.y * screen.get_height()),
                    )
                if play_rect.collidepoint(position):
                    return True
                if quit_rect.collidepoint(position):
                    quit_game(screen)
                    return False

        screen.fill ( (0 , 0 , 0) )
        title = title_font.render("Road to Revolution", True, (255, 255, 255))
        screen.blit(title, title.get_rect(center=(200, 90)))
        pygame.draw.rect(screen, (106, 90, 205), play_rect)
        pygame.draw.rect(screen, (106, 90, 205), quit_rect)
        screen.blit(button_font.render("Play Game", True, (255, 255, 255)),
                    button_font.render("Play Game", True, (255, 255, 255)).get_rect(center=play_rect.center))
        screen.blit(button_font.render("Quit Game", True, (255, 255, 255)),
                    button_font.render("Quit Game", True, (255, 255, 255)).get_rect(center=quit_rect.center))
        pygame.display.flip ( )
        await asyncio.sleep(0)

async def name_loop(screen):
    saved_text = ""
    font = pygame.font.Font(None, 30)
    small_font = pygame.font.Font(None, 22)
    input_rect = pygame.Rect(40, 150, 320, 50)

    while True:
        events = pygame.event.get ( )
        for event in events :
            if event.type == pygame.QUIT :
                return saved_text or "Player"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return saved_text.strip() or "Player"
                if event.key == pygame.K_BACKSPACE:
                    saved_text = saved_text[:-1]
                elif event.unicode and event.unicode.isprintable():
                    if len(saved_text) < 24:
                        saved_text += event.unicode

        screen.fill ( (0 , 0 , 0) )
        screen.blit(font.render("Enter your name", True, (255, 255, 255)),
                    (40, 90))
        pygame.draw.rect(screen, (255, 255, 255), input_rect, 2)
        screen.blit(font.render(saved_text or "Your name...", True,
                                (220, 220, 220) if saved_text else (120, 120, 120)),
                    (50, 163))
        screen.blit(small_font.render("Press Enter to continue", True, (200, 200, 200)),
                    (40, 220))
        pygame.display.flip ( )
        await asyncio.sleep(0)