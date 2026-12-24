import sys
import pygame
import pygame_widgets
from pygame_widgets.button import Button
from pygame_widgets.textbox import TextBox

def quit_game() :
    pygame.quit ( )
    sys.exit ( )
def start_menu(screen) :
    started = False
    title_font = pygame.font.Font(None,24)

    def start_game() :
        play_button.hide ( )
        quit_button.hide ( )
        nonlocal started 
        started = True


    play_button = Button (
        screen , 150 , 140 , 140 , 50 ,
        text='Play Game' ,
        font=title_font ,
        fontSize=20 ,
        margin=20 ,
        inactiveColour=(106 , 90 , 205) ,  # slateblue RGB
        hoverColour=(255 , 218 , 3) ,  # sunflower RGB
        pressedColour=(0 , 255 , 0) ,  # red RGB
        onClick=start_game
    )

    quit_button = Button (
        screen , 150 , 230 , 140 , 50 ,
        text='Quit Game' ,
        font=title_font ,
        fontSize=20 ,
        margin=20 ,
        inactiveColour=(106 , 90 , 205) ,
        hoverColour=(255 , 218 , 3) ,
        pressedColour=(255 , 0 , 0) ,
        onClick=quit_game
    )
    while not started :
        events = pygame.event.get ( )
        for event in events :
            if event.type == pygame.QUIT :
                quit_game ( )

        screen.fill ( (0 , 0 , 0) )

        # 3. Let pygame_widgets draw the buttons and handle clicks
        pygame_widgets.update ( events )
        pygame.display.update ( )

def name_loop(screen):
    saved_text = ""
    submitted = False

    def save_input() :
        nonlocal saved_text,submitted
        saved_text = name_input.getText ( )
        name_input.hide()
        submitted = True
        print ( f"Stored in variable: {saved_text}" )

    name_input = TextBox (
        screen , 5 , 6 , 300 , 50 ,
        fontSize=30 ,
        placeholderText='Enter your name here...' ,
        onSubmit=save_input
    )
    while not submitted :
        events = pygame.event.get ( )
        for event in events :
            if event.type == pygame.QUIT :
                quit_game ( )

        screen.fill ( (0 , 0 , 0) )

        # 3. Let pygame_widgets draw the buttons and handle clicks
        pygame_widgets.update ( events )
        pygame.display.update ( )
    return saved_text