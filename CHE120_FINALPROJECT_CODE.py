#Janelle Jeganathan (J.J.)- 21246530
#Stas Kostanenke (S.K.)- 21239319

# Game design, and rule book done by J.J.
# Code, comments, and annotations done by J.J. and S.K.
# Trivia questions: S.K.
# Presentation Done by J.J. and S.K. 

# -------------------SOURCES--------------------------

# Colour Values found on CodeRivers Website #J.J.
# Pygame Library for special events and keys: Pygame Documentation (pygame.org/docs) #J.J.
# New Coding Methods: Telusko (Youtube) #J.J.



#--------------HOW THE GAME CODE WORKS----------------

# a) Entire game runs in a while loop  #J.J.
# b) Variable PAGE represents the screen frame as to which the user is on at a certain point. #J.J.
#    EX/ "GAME OVER", "Rose Room" #J.J.
# c) The game loop is split into 2 main parts: #J.J.
#    1) The Event Section: This section interprets the user input like pressing certain keys or mouse clicks.  #J.J.
#       (this is through using the pygame library methods).   #J.J.
#    2) The Page Layout Section: This section codes what a given page visually looks like with #J.J.
#       images, text, buttons, etc.. This gets activated after the events are performed in a page's corresponding #J.J.
#       event section. #J.J.
# d) Moving between screen frames is represented by changing the value of the PAGE variable #J.J.
# e) Story text is stored in lists, and the INDEX variable tracks which line in the list is outputted onto the screen. #J.J.
#    Each click on the next button increases the INDEX variable in which moves onto the next line in the list. #J.J.


import pygame


#----------Initialize Pygame Library-----------------

# Must be initialized to use the special pygame features #J.J.

pygame.init()


#-------------------Window Set-up---------------------

# The game is designed on a 800 x 600 pixel canvas, so everything created underneath this section #J.J.
# (EX/ buttons and text) displayed with these dimensions in mind. #J.J.

SCREEN_WIDTH = 800 #J.J.
SCREEN_HEIGHT = 600 #J.J.
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN) #J.J.
GAME_NAME = pygame.display.set_caption("Escape RCH") #J.J.

#-------------------Define Colours------------------------

# Colour values found on CodeRivers.org

BLACK = (0,0,0) #J.J.
WHITE = (255,255,255) #J.J.
GREY = (120,120,120) #J.J.
RED = (250,0,0) #J.J.
GREEN = (0,250,0) #J.J.
BLUE = (0,0,250) #J.J.


#----------------------Text Fonts-------------------------

# Three sizes of font with the regular font style. #J.J.
# This is so the titles, headings, and normal story text can be easily differentiated. #J.J.

FONT = pygame.font.Font(None, 32) #J.J.
TITLE_FONT = pygame.font.Font(None,100) #J.J.
HEADING_FONT = pygame.font.Font(None, 50) #J.J.

#---------------------Backgrounds--------------------------- 

def scaled_background(filename): #J.J.
    '''
    Returns a scaled image version of the inputted image file to the previous screens dimensions
    
    (filename) -> str
    
    Background pictures inputted come in different sizes, so scaling each one through this function
    makes every background fill the entire window
    
    '''
    image = pygame.image.load(filename) #J.J.
    return pygame.transform.scale(image, (SCREEN_WIDTH, SCREEN_HEIGHT)) #J.J.


# Different Background Types for each Page #J.J.

BLACKSCREEN = scaled_background('BLACK SCREEN.jpg') #J.J.
THREE_DOOR_OPTIONS = scaled_background('3 OPTIONS.png') #J.J.
DOOR_TO_GAME = scaled_background('DOOR.jpg') #J.J.
HALLWAY_TO_OPTIONS = scaled_background('WALKOUT.jpg') #J.J.
BATTLE_CLASSROOM = scaled_background('BATTLE.jpg') #J.J.
ESCAPE_STAIRS = scaled_background('ENDING-YOU ESCAPED.png') #J.J.
RCH = scaled_background('RCH.jpeg') #J.J.
EERIE = scaled_background('EERIE.jpg') #J.J.
FREEDOM = scaled_background('FREEDOM.jpg') #J.J.
BOSS_STAIRWELL = scaled_background('1p4ix2obgefc1.jpg') # S.K.

#--------------IN-GAME VARIABLES--------------

# These are the keys that start the game from the menu page. A set is used
# so that there are no duplicates in the data.  #J.J.

START_KEY = {pygame.K_SPACE,pygame.K_RETURN} #J.J.

# This is the key that quits the game from whatever page. #J.J.
# A set is also used to contain this data to eliminate potential duplicates. #J.J.

QUIT_KEY = {pygame.K_ESCAPE} #J.J.
RESTART_KEY = pygame.K_r # S.K.


# This is what the player has typed so far in the Student's Name box in the "name_input" Page. #J.J.
# It is empty so that when the player types that is what will come up in the box. #J.J.
PLAYER_NAME = "" #J.J.


# This is what screen the game starts on #J.J.

PAGE = "menu" #J.J.
CURRENT_LEVEL_PAGE = None # S.K.


# This is what the player has typed so far in each professors room #J.J.
# EX/ "Rose Room" Page and "Pendar Room" Page #J.J.
# It is empty so that when the player types that is what will come up in the box. #J.J.

ANSWER_ROSE = "" #J.J.
ANSWER_PENDAR = "" #J.J.
ANSWER_JORDAN = "" #J.J.
ANSWER_MO = "" #J.J.
ANSWER_MILAD = "" #J.J.
ANSWER_MICHAEL = "" #J.J.
ANSWER_FINAL_BOSS = "" # S.K.

BOSS_PLAYER_HP = 100 # S.K.
BOSS_MILAD_HP = 100 # S.K.
BOSS_STATUS = "Type your answer and press ENTER!" # S.K.




#---------------Button and Boxes----------------------

# pygame.Rect(x, y, width, height). A Rect method is used so that #J.J.
# the shape created with the variables inside the method can be drawn #J.J.
# on the screen and also be checked for event types (mouse clicks). #J.J.

NEXT_BUTTON = pygame.Rect(550,530,200,50) #J.J.                                        
TEXT_BOX = pygame.Rect(0,520,800,540) #J.J.
GREY_BOX = pygame.Rect(100,150, 500, 200) #J.J.
RESTART_LEVEL_BUTTON = pygame.Rect(100, 230, 280, 55) # S.K.


# These are the three door buttons on the "3 doors" Page. #J.J.

OPTION1 = pygame.Rect(30,200,200,50) #J.J.
OPTION2 = pygame.Rect(350,200,200,50) #J.J.
OPTION3 = pygame.Rect(570,200,200,50) #J.J.

#------------------Professor Pictures--------------------

PENDAR = pygame.image.load("PENDAR.jpg") #J.J.
JORDAN = pygame.image.load("JORDAN.png") #J.J.
ROSE = pygame.image.load("ROSE.jpg") #J.J.
MO = pygame.image.load("MO.png") #J.J.
MICHAEL = pygame.image.load("MICHAEL.png") #J.J.
MILAD = pygame.image.load("MILAD.png") #J.J.
FINAL_BOSS_MILAD = pygame.image.load("MILAD.png") # S.K.



#-----------------Story Text and Indexes----------------

# Each index says which line of its story list is currently showing. Clicking next button adds 1 to the index. #J.J.
# Going past the end of the list moves to the next page. #J.J.

LORE_INDEX = 0    #J.J.      # intro story in the RCH classroom (PAGE == "lore")
LORE2_INDEX = 0   #J.J.      # the unusual door (PAGE == "door")
LORE3_INDEX = 0   #J.J.      # hallway after the door (PAGE == "hallway")
LORE4_INDEX = 0   #J.J.      # 3 doors choice (PAGE == "3 doors" or PAGE == "3 doors v.2")
LORE5_INDEX = 0   #J.J.      # floor 2 hallway (PAGE == "Hallway v.2")
LORE6_INDEX = 0   #J.J.      # the stairs ending (PAGE == "the stairs")


# One index variable per professor so each room keeps track of its own dialogue! #J.J.

LOREROSE_INDEX = 0    #J.J.
LOREPENDAR_INDEX = 0  #J.J.
LOREJORDAN_INDEX = 0  #J.J.
LOREMILAD_INDEX = 0   #J.J.
LOREMO_INDEX = 0      #J.J.
LOREMICHAEL_INDEX = 0 #J.J.
LORE_FINAL_BOSS_INDEX = 0 # S.K.


def reset_level(level_page): # S.K.
    global LOREROSE_INDEX, ANSWER_ROSE # S.K.
    global LOREPENDAR_INDEX, ANSWER_PENDAR # S.K.
    global LOREJORDAN_INDEX, ANSWER_JORDAN # S.K.
    global LOREMO_INDEX, ANSWER_MO # S.K.
    global LOREMICHAEL_INDEX, ANSWER_MICHAEL # S.K.
    global LOREMILAD_INDEX, ANSWER_MILAD # S.K.
    global LORE_FINAL_BOSS_INDEX, ANSWER_FINAL_BOSS, BOSS_PLAYER_HP, BOSS_MILAD_HP, BOSS_STATUS # S.K.

    if level_page == "Rose Room": # S.K.
        LOREROSE_INDEX = 0 # S.K.
        ANSWER_ROSE = "" # S.K.
    elif level_page == "Pendar Room": # S.K.
        LOREPENDAR_INDEX = 0 # S.K.
        ANSWER_PENDAR = "" # S.K.
    elif level_page == "Jordan Room": # S.K.
        LOREJORDAN_INDEX = 0 # S.K.
        ANSWER_JORDAN = "" # S.K.
    elif level_page == "Mo Room": # S.K.
        LOREMO_INDEX = 0 # S.K.
        ANSWER_MO = "" # S.K.
    elif level_page == "Michael Room": # S.K.
        LOREMICHAEL_INDEX = 0 # S.K.
        ANSWER_MICHAEL = "" # S.K.
    elif level_page == "Milad Room": # S.K.
        LOREMILAD_INDEX = 0 # S.K.
        ANSWER_MILAD = "" # S.K.
    elif level_page == "Final Boss Room": # S.K.
        LORE_FINAL_BOSS_INDEX = 0 # S.K.
        ANSWER_FINAL_BOSS = "" # S.K.
        BOSS_PLAYER_HP = 100 # S.K.
        BOSS_MILAD_HP = 100 # S.K.
        BOSS_STATUS = "Type your answer and press ENTER!" # S.K.


# Lore lists, one string per click of next button with using corresponding index variable. #J.J.
# Coding for the one string per click is done in the corresponding event section below! #J.J.

LORE = ['ZzzzZzzzzZzzzZ... Hm?',"You wake up from deep but well-needed nap" , #J.J.
        "It's quiet and eerie... Where are you?", #J.J.
        "You realize that you have slept through all", #J.J.
        "your afternoon classes at RCH! Oh no!", #J.J.
        'There is nobody left in the classroom...', #J.J.
        'You quickly pack away your school stuff and leave the classroom.', #J.J.
        "Hopefully you can make your way back home in one piece..."]    #J.J.

LORE2 = ["You come across an unusual door...", #J.J.
         "You have never seen it before...",  #J.J.
         "You open it reluctantly.."]   #J.J.

LORE3 = ["This is definitely not RCH!!"] #J.J.

LORE4 = ["You come across 3 different doors", #J.J.
         "Which door do you choose to go through?"] #J.J.

LORE5 = ["Ughh.. You still haven't found an exit"] #J.J.

LORE6 = ["Is that sunlight?", "Have you already escaped RCH?"] #J.J.



# Professor dialogue. The word PLAYER_NAME is changed to variable when written in the name_input page. #J.J.
# The LAST line of each list is the question, and reaching it from "dialogue mode" to "answer mode" #J.J.
# where the player is able to write their answer to the question. #J.J.

LOREROSE = ["Hello 'PLAYER_NAME'", "It is I, Rose!!" , #J.J.
            "If you can answer my calculus problem...", #J.J.
            "Only then...", "...you may proceed onto the next floor...", #J.J.
            "QUESTION: What is the integral from 0 to cuberoot(201) of x^2 dx?"] #J.J.

LOREPENDAR = ["Hello 'PLAYER_NAME'", "It is I, Pendar!!" , #J.J.
              "If you can answer my python problem...", "Only then...", #J.J.
              "...you may proceed onto the next floor...", #J.J.
              "QUESTION: What is the data type for True/False values?"] #J.J.

LOREJORDAN = ["Hello 'PLAYER_NAME'", "It is I, Jordan!!" ,#J.J.
              "If you can answer my linear algebra problem...", #J.J.
              "Only then...", "...you may proceed onto the next floor...", #J.J.
              "QUESTION: What do you call a rectangular grid of numbers?"] #J.J.

LOREMO = ["Hello 'PLAYER_NAME'", "It is I, Mo!!" , #J.J.
          "If you can answer my soap design problem...", #J.J.
          "Only then...","...you may proceed onto the next floor...", #J.J.
          "QUESTION: Another word for an ionic compound is..."] #J.J.

LOREMICHAEL = ["Hello 'PLAYER_NAME'", "It is I, Michael!!" , #J.J.
               "If you can answer my chemistry problem...", "Only then...", #J.J.
               "...you may proceed onto the next floor...", #J.J.
               "QUESTION: What is the mass of one mole of a substance called?"] #J.J.

LOREMILAD = ["Hello 'PLAYER_NAME'", "It is I, MILAD KAMKAR!!" , #J.J.
             "Solve my material balance problem...", #J.J.
             "Only then...","...you may proceed onto the next floor...", #J.J.
             "QUESTION: What does DOF stand for?"] #J.J.

LORE_FINAL_BOSS = [ "Hello 'PLAYER_NAME'...", # S.K.
                    "You beat me on the second floor,",
                    "but you aren't out of RCH yet!", # S.K.
                    "I am FINAL BOSS MILAD!", # S.K.
                    "FINAL QUESTION: What is the best engineering?" ] # S.K.


#-----------------------GAME LOOP-------------------------------------------------------------------

# A while loop is used (not a for loop) because the game must keep running until the player chooses to quit. #J.J.
# Inside it, the for loop goes through every input event from the player, and the if/elif statements checks which Page #J.J.
# the player is on and runs the corresponding code #J.J.

run = True #J.J.
while run == True:  #J.J.                                                                   


#-----------------------Event Section----------------------------------------------------------------

# Each 'event' is an input from the player (pressing a key, a mouse click, etc.) #J.J.
# Checking the Page first means that the user input that interacts with the code for a certain page #J.J.
# only does something on the certain page and not anywhere else. #J.J.

    for event in pygame.event.get(): #J.J.

        # Pressing ESC button allows for player to leave game at any page #J.J.
        # whenever! #J.J.
        
        if event.type == pygame.QUIT: #J.J.
            run = False #J.J.
            
        elif event.type == pygame.KEYDOWN and event.key in QUIT_KEY: #J.J.
            run = False #J.J.
          
        # When run = False, game exits the while loop and then activates pygame.quit(). #J.J.
           
#------------MENU------------------------------------------------------------------------------------

        # Space or Enter starts the game. Any other input does nothing therefore else returning none. #J.J.
        
        elif PAGE == "menu": #J.J.
            if event.type == pygame.KEYDOWN: #J.J.
                if event.key in START_KEY:   #J.J.                                            
                    PAGE = "name_input" #J.J.
                else:                   #J.J.                                        
                    None                #J.J.
                
#------------STARTING PAGE---------------------------------------------------------------------------

        # The player types their name, which is shown later in the professors dialogue.    #J.J.     

        elif PAGE == "name_input": #J.J.
            if event.type == pygame.KEYDOWN:    #J.J.                                        
                if event.key == pygame.K_BACKSPACE:   #J.J.                                   
                    PLAYER_NAME = PLAYER_NAME[:-1:]   #J.J.
                    
                    # [:-1:] keeps everything except the last character, acts as a backspace #J.J.
                    
                elif len(PLAYER_NAME) < 15 and event.unicode.isprintable():  #J.J.           
                    PLAYER_NAME += event.unicode             #J.J.
                    
                    # event.unicode gives the actual character typed. EX/ Shift + a gives "A" #J.J.
                    # isprintable() doesn't include keys that aren't valid characters like #J.J.
                    # the enter key and the tab key. #J.J.
                    # The limit of 15 keeps the name inside the box on screen.   #J.J.
                                                                                                
                else:   #J.J.
                    None   #J.J.
                    
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:  #J.J.
                
            #.MOUSEBUTTONDOWN is an event type that means any activity from mouse and  #J.J.
            # event.button == 1 means left click! #J.J.
            
                    if NEXT_BUTTON.collidepoint(event.pos) and len(PLAYER_NAME) <= 15 and len(PLAYER_NAME.strip()) > 0:   #J.J.
                        PAGE = "lore" #J.J.
     

#-------------Lore Page-----------------------------------------------------------------------------

        # Intro lore story of being stuck at RCH. Every left click on the next button make the index go up by one #J.J.
        # and therefore reveals one more line. When the lines run out, game moves on to next page.    #J.J. 
        
        elif PAGE == "lore": #J.J.
             if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1: #J.J.
                 if NEXT_BUTTON.collidepoint(event.pos): #J.J.
                     LORE_INDEX += 1 #J.J.                                    
                     if LORE_INDEX >= len(LORE):       #J.J.                                
                         PAGE = "door" #J.J.
                     else:                     #J.J.
                         None                  #J.J.
                     
                        
#-------------Door to Game--------------------------------------------------------------------------

        # Same coding layout as the lore page but with using the LORE2 list.
        
        elif PAGE == "door":          #J.J.                                                  
            if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1:#J.J.
                if NEXT_BUTTON.collidepoint(event.pos):#J.J.
                    LORE2_INDEX += 1#J.J.
                    if LORE2_INDEX >= len(LORE2):#J.J.
                        PAGE = "hallway"#J.J.
                    
        
#------------Hallway to Options---------------------------------------------------------------------

        # Same coding layout as the lore page but with using the LORE3 list.
        
        elif PAGE == "hallway":                  #J.J.                                        
            if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1: #J.J.
                if NEXT_BUTTON.collidepoint(event.pos): #J.J.
                    LORE3_INDEX += 1 #J.J.
                    if LORE3_INDEX >= len(LORE3): #J.J.
                        PAGE = "3 doors" #J.J.

#------------3 Options------------------------------------------------------------------------------

        # This is the first floor of two. The player has to pick a door. #J.J.
        # First, when the player is put in the page they must click through all  #J.J.
        # the lore lines, and then at the very last lore line, the door options #J.J.
        # are shown instead and the player must click one of the options to progress #J.J.
        # through the game. #J.J.


        elif PAGE == '3 doors': #J.J.
            if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1: #J.J.
               if LORE4_INDEX < len(LORE4)-1:                             #J.J.             
                   if NEXT_BUTTON.collidepoint(event.pos):                #J.J.              
                        LORE4_INDEX +=1                                   #J.J.
                        
               else:
                   if OPTION1.collidepoint(event.pos):
                            CURRENT_LEVEL_PAGE = 'Pendar Room' # S.K.
                            PAGE = 'Pendar Room'
                   elif OPTION2.collidepoint(event.pos):
                            CURRENT_LEVEL_PAGE = 'Jordan Room' # S.K.
                            PAGE = 'Jordan Room'
                   elif OPTION3.collidepoint(event.pos):
                            CURRENT_LEVEL_PAGE = 'Rose Room' # S.K.
                            PAGE = 'Rose Room'
        
        
        
#-------------profs on floor 1 battle------------------------------------------------------------

        # All 6 of the professor rooms are coded in the same layout: #J.J.
        # a) while the dialogue lines (lore lines) remain on the screen, player must #J.J.
        #    click next button to increase the index of what dialogue line is being shown. #J.J.
        # b) on the last line, which is the question being asked, the player is now able to type #J.J.
        #    an answer. Same coding style as the name_input Page in terms of writing a value. #J.J.
        #    Pressing the enter key checks the answer. #J.J.
        # c) A correct answer moves the player up onto the next page, a wrong answer brings the #J.J.
        #    player onto the "GAME OVER" Page. #J.J.
        
        elif PAGE == 'Rose Room': #J.J.
            if LOREROSE_INDEX < len(LOREROSE)-1:  #J.J.
                if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1:   #J.J.        
                   if NEXT_BUTTON.collidepoint(event.pos):                      #J.J.        
                        LOREROSE_INDEX +=1#J.J.
            else:                                                       #J.J.
                if event.type == pygame.KEYDOWN:                            #J.J.            
                    if event.key == pygame.K_BACKSPACE:                       #J.J.          
                        ANSWER_ROSE = ANSWER_ROSE[:-1:]                   #J.J.
               
                    
                    elif event.key == pygame.K_RETURN:                     #J.J.
                        if ANSWER_ROSE.strip() == "67":                    #J.J.
                            
                        # .strip() method is used so that a space at the end of the #J.J.
                        # correct answer still is correct #J.J. 
                            
                          PAGE = "Hallway v.2"                             #J.J.
                          
                        else:                                               
                            CURRENT_LEVEL_PAGE = 'Rose Room' # S.K.
                            PAGE = 'GAME OVER'
                    
                    elif len(ANSWER_ROSE) < 10 and event.unicode.isprintable():   #J.J.
                        ANSWER_ROSE += event.unicode                              #J.J.
                        
                        
        # Same coding layout as Rose's Room. the .lower() method makes the users #J.J.
        # answer-check ignore capitalization #J.J.
                               
        elif PAGE == 'Pendar Room': #J.J.
            if LOREPENDAR_INDEX < len(LOREPENDAR)-1:  #J.J.
                if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1:   #J.J.       
                   if NEXT_BUTTON.collidepoint(event.pos):                #J.J.              
                        LOREPENDAR_INDEX +=1           #J.J.
            else:
                if event.type == pygame.KEYDOWN:                    #J.J.                   
                    if event.key == pygame.K_BACKSPACE:            #J.J.                    
                        ANSWER_PENDAR = ANSWER_PENDAR[:-1:]         #J.J.
                    elif event.key == pygame.K_RETURN:               #J.J.
                        if ANSWER_PENDAR.strip().lower() in {"boolean", "bool", "a boolean", "booleans"}:  #J.J.
                            PAGE = "Hallway v.2"   #J.J.
                        else: 
                            CURRENT_LEVEL_PAGE = 'Pendar Room' # S.K.
                            PAGE = 'GAME OVER'
                    elif len(ANSWER_PENDAR) < 10 and event.unicode.isprintable():
                        ANSWER_PENDAR += event.unicode
                        
                        
        # Same coding layout as Rose's Room.      #J.J.           
        
        elif PAGE == 'Jordan Room':                #J.J.
            if LOREJORDAN_INDEX < len(LOREJORDAN)-1:  #J.J.
                if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1:    #J.J.      
                   if NEXT_BUTTON.collidepoint(event.pos):   #J.J.
                      LOREJORDAN_INDEX += 1             #J.J.
            else:
                if event.type == pygame.KEYDOWN:        #J.J.                                
                    if event.key == pygame.K_BACKSPACE:      #J.J.                          
                        ANSWER_JORDAN = ANSWER_JORDAN[:-1:]  #J.J.
                    elif event.key == pygame.K_RETURN:    #J.J.
                        if ANSWER_JORDAN.strip().lower() in {"matrices", "matrix", "matrixes"}: #J.J.
                            PAGE = "Hallway v.2"         #J.J.
                        else: 
                            CURRENT_LEVEL_PAGE = 'Jordan Room' # S.K.
                            PAGE = 'GAME OVER'
                    elif len(ANSWER_JORDAN) < 10 and event.unicode.isprintable():
                        ANSWER_JORDAN += event.unicode
                        
                        
#-----------------Floor 2- hallway...----------------

        # Same coding layout as the lore page but with using the LORE5 list. #J.J.

        elif PAGE == "Hallway v.2":               #J.J.                                      
            if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1:   #J.J.
                if NEXT_BUTTON.collidepoint(event.pos):  #J.J.
                    LORE5_INDEX += 1         #J.J.
                    if LORE5_INDEX >= len(LORE5): #J.J.
                          PAGE = "3 doors v.2"       #J.J.
                        
                        
                        
#-----------------Floor 2- 3 door options!----------------

        # This is floor two of two. This follows the same coding layout as Page == '3 doors'. #J.J.
        # Both use same LORE4_INDEX but the doors lead to different professors. #J.J.

        elif PAGE == '3 doors v.2':#J.J.
            
        # Makes sure the page jumps to the last line where the door buttons are clickable. #J.J.
        
            LORE4_INDEX = 1
            if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1:#J.J.
               if LORE4_INDEX < len(LORE4)-1:                    #J.J.                       
                   if NEXT_BUTTON.collidepoint(event.pos):         #J.J.                     
                        LORE4_INDEX +=1 #J.J.
                        
               else:
                   if OPTION1.collidepoint(event.pos):
                            CURRENT_LEVEL_PAGE = 'Mo Room' # S.K.
                            PAGE = 'Mo Room'
                   elif OPTION2.collidepoint(event.pos):
                            CURRENT_LEVEL_PAGE = 'Michael Room' # S.K.
                            PAGE = 'Michael Room'
                   elif OPTION3.collidepoint(event.pos):
                            CURRENT_LEVEL_PAGE = 'Milad Room' # S.K.
                            PAGE = 'Milad Room'
        
        
#---------------Profs on floor 2 battle!-----------------
        
        # Same coding layout as the floor 1 professors, but the correct answer leads to the #J.J.
        # stairs (the way out) instead of another floor! #J.J.


        # One of the potential answers to Mo's room is larger than the normal  #J.J.
        # length check so the length check for his room will be 15! #J.J.

        elif PAGE == 'Mo Room': #J.J.
            if LOREMO_INDEX < len(LOREMO)-1:  #J.J.
                if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1:      #J.J.     
                   if NEXT_BUTTON.collidepoint(event.pos):       #J.J.                       
                        LOREMO_INDEX +=1     #J.J.
            else:
                if event.type == pygame.KEYDOWN:                 #J.J.                      
                    if event.key == pygame.K_BACKSPACE:         #J.J.                        
                        ANSWER_MO = ANSWER_MO[:-1:]              #J.J.
                    elif event.key == pygame.K_RETURN:           #J.J.
                        
                        # By putting the answers in a set, the game can accept both #J.J.
                        # singular and plural form. #J.J.
                        
                        if ANSWER_MO.strip().lower() in {"salt", "salts", "ionic salt", "ionic salts"}:   #J.J.
                            PAGE = "the stairs"   #J.J.
                        else: 
                            CURRENT_LEVEL_PAGE = 'Mo Room' # S.K.
                            PAGE = 'GAME OVER'
                    elif len(ANSWER_MO) < 15 and event.unicode.isprintable():
                        ANSWER_MO += event.unicode
                        
                               
        # One of the potential answers to Michael's room is larger than the normal  #J.J.
        # length check so the length check for his room will be 15! #J.J.
                        
        elif PAGE == 'Michael Room':    #J.J.
            if LOREMICHAEL_INDEX < len(LOREMICHAEL)-1:  #J.J.
                if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1:     #J.J.      
                   if NEXT_BUTTON.collidepoint(event.pos):                 #J.J.             
                        LOREMICHAEL_INDEX +=1 #J.J.
            else:
                if event.type == pygame.KEYDOWN:              #J.J.                        
                    if event.key == pygame.K_BACKSPACE:         #J.J.                       
                        ANSWER_MICHAEL = ANSWER_MICHAEL[:-1:]    #J.J.
                    elif event.key == pygame.K_RETURN:           #J.J.
                        if ANSWER_MICHAEL.strip().lower() in {"molar mass", "molar weight", "the molar mass"}: #J.J.
                            PAGE = "the stairs"                  #J.J.
                        else: 
                            CURRENT_LEVEL_PAGE = 'Michael Room' # S.K.
                            PAGE = 'GAME OVER'
                    elif len(ANSWER_MICHAEL) < 15 and event.unicode.isprintable():
                        ANSWER_MICHAEL += event.unicode
                        
                        
        # The answer to Milad's room is longer than the normal length checks #J.J.
        # so the length check on the typing limit for his room is 20 characters  #J.J.
        # instead of 10! #J.J.
                        
        elif PAGE == 'Milad Room': #J.J.
            if LOREMILAD_INDEX < len(LOREMILAD)-1:  #J.J.
                if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1:  #J.J.        
                   if NEXT_BUTTON.collidepoint(event.pos):          #J.J.                   
                        LOREMILAD_INDEX +=1 #J.J.
            else:
                if event.type == pygame.KEYDOWN:    #J.J.                                    
                    if event.key == pygame.K_BACKSPACE: #J.J.                            
                        ANSWER_MILAD = ANSWER_MILAD[:-1:] #J.J.
                    elif event.key == pygame.K_RETURN: #J.J.
                        if ANSWER_MILAD.strip().lower() in {"degree of freedom", "degrees of freedom"}: #J.J.
                            CURRENT_LEVEL_PAGE = 'Final Boss Room' # S.K.
                            reset_level('Final Boss Room') # S.K.
                            PAGE = 'Final Boss Room' # S.K.
                        else: 
                            CURRENT_LEVEL_PAGE = 'Milad Room' # S.K.
                            PAGE = 'GAME OVER'
                    elif len(ANSWER_MILAD) < 20 and event.unicode.isprintable():
                        ANSWER_MILAD += event.unicode


        elif PAGE == 'Final Boss Room': # S.K.
            CURRENT_LEVEL_PAGE = 'Final Boss Room' # S.K.
            if LORE_FINAL_BOSS_INDEX < len(LORE_FINAL_BOSS) - 1: # S.K.
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1: # S.K.
                    if NEXT_BUTTON.collidepoint(event.pos): # S.K.
                        LORE_FINAL_BOSS_INDEX += 1 # S.K.
            else: # S.K.
                if event.type == pygame.KEYDOWN: # S.K.
                    if event.key == pygame.K_BACKSPACE: # S.K.
                        ANSWER_FINAL_BOSS = ANSWER_FINAL_BOSS[:-1:] # S.K.
                    elif event.key == pygame.K_RETURN: # S.K.
                        if ANSWER_FINAL_BOSS.strip().lower() in {"chemical engineering", "chem eng", "chemical"}: # S.K.
                            BOSS_MILAD_HP = 0 # S.K.
                            ANSWER_FINAL_BOSS = "" # S.K.
                            PAGE = "the stairs" # S.K.
                        else: # S.K.
                            BOSS_PLAYER_HP -= 50 # S.K.
                            ANSWER_FINAL_BOSS = "" # S.K.
                            if BOSS_PLAYER_HP <= 0: # S.K.
                                PAGE = 'GAME OVER' # S.K.
                            else: # S.K.
                                BOSS_STATUS = "Wrong! Milad dealt 50 damage! Try again!" # S.K.
                    elif len(ANSWER_FINAL_BOSS) < 25 and event.unicode.isprintable(): # S.K.
                        ANSWER_FINAL_BOSS += event.unicode # S.K.


        elif PAGE == 'GAME OVER': # S.K.
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1: # S.K.
                if RESTART_LEVEL_BUTTON.collidepoint(event.pos) and CURRENT_LEVEL_PAGE is not None: # S.K.
                    reset_level(CURRENT_LEVEL_PAGE) # S.K.
                    PAGE = CURRENT_LEVEL_PAGE # S.K.
            elif event.type == pygame.KEYDOWN and event.key == RESTART_KEY: # S.K.
                if CURRENT_LEVEL_PAGE is not None: # S.K.
                    reset_level(CURRENT_LEVEL_PAGE) # S.K.
                    PAGE = CURRENT_LEVEL_PAGE # S.K.


#---------------------------THe stairs....---------------------

        # Ending story after beating floor 2 professor. Same layout as the lore #J.J.
        # page, but instead using LORE6 list and index. Then goes to "Freedom" #J.J.
        # page. #J.J.

        elif PAGE == "the stairs":                #J.J.                                     
            if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1: #J.J.
                 if NEXT_BUTTON.collidepoint(event.pos): #J.J.
                     LORE6_INDEX += 1 #J.J.
                     if LORE6_INDEX >= len(LORE6): #J.J.
                           PAGE = "Freedom" #J.J.
                        

#-------------------------PAGE LAYOUTS SECTION ------------------------------

    # activates the page after all of the events, are done in the corresponding event section, #J.J.
    # so that the screen shows the more recent page. #J.J.
    # .blit() method copies an image or a text onto the screen in a certain page #J.J.
    # Text for a page is made by first using the .render() method, which turns a string into an #J.J.
    # image, then .blit() puts that image onto the screen using an (x, y) position. #J.J.


    if PAGE == "menu": #J.J.
        SCREEN.blit(RCH, (0,0))    # (0,0) is the top-left corner    #J.J.
        title = TITLE_FONT.render("Escape RCH", False, RED)          #J.J.
        SCREEN.blit(title, (100,80))                                 #J.J.
        prompt = FONT.render("Press SPACE or ENTER to start", False, BLACK)   #J.J.
        SCREEN.blit(prompt, (120,155))                               #J.J.
        
        
    # this is the name input page: grey box, heading, PLAYER_NAME, and  #J.J.
    # next button #J.J.
        
        
    elif PAGE == "name_input":          #J.J.
        SCREEN.blit(EERIE, (0,0))        #J.J.
        pygame.draw.rect(SCREEN, GREY, GREY_BOX) #J.J.
        title = HEADING_FONT.render("Enter Student's Name: ", False, WHITE) #J.J.
        SCREEN.blit(title, (150,200)) #J.J.
        prompt = FONT.render(PLAYER_NAME, False, WHITE) #J.J.
        SCREEN.blit(prompt, (150,250)) #J.J.
        
        pygame.draw.rect(SCREEN, RED, NEXT_BUTTON) #J.J.
        label = FONT.render("Left Click NEXT", False, WHITE) #J.J.
        SCREEN.blit(label, (565,545)) #J.J.
                
        label = HEADING_FONT.render("CANNOT EXCEED 15 CHARACTERS", False, RED) #J.J.
        SCREEN.blit(label, (50,50)) #J.J.
            
    # this is the lore page: outputs all the lore lines on the same page,   #J.J.
    # with having the first one be on the top of the screen, and every other  #J.J.
    # slightly lower than the other. #J.J.
        
    elif PAGE == "lore": #J.J.
        SCREEN.blit(BLACKSCREEN, (0,0)) #J.J.
        for LORE_TEXT in range(LORE_INDEX+1):    #J.J.

        #+1 on lore index because if not range does not include last lore #J.J.
        #index! range stops before last number!!! #J.J.
        
            text = FONT.render(LORE[LORE_TEXT], False, WHITE) #J.J.
            SCREEN.blit(text , (45 ,75 + (LORE_TEXT + 1)*40)) #J.J.  
        
        #+1 on lore text so the y value on lore text can go lower for each  #J.J.
        #lore index #J.J.
         
        pygame.draw.rect(SCREEN, RED, NEXT_BUTTON) #J.J.
        label = FONT.render("Left Click NEXT", False, WHITE) #J.J.
        SCREEN.blit(label, (565,545)) #J.J.
        
        
    # This is the door page: scaled background image, black text bar, one line of  #J.J.
    # lore per click with the next button. #J.J.
        
    elif PAGE == 'door': #J.J.
        SCREEN.blit(DOOR_TO_GAME, (0,0)) #J.J.
        
        pygame.draw.rect(SCREEN, BLACK, TEXT_BOX) #J.J.
        text = FONT.render(LORE2[LORE2_INDEX], False, WHITE) #J.J.
        SCREEN.blit(text , (50,535)) #J.J.
        
        pygame.draw.rect(SCREEN, RED, NEXT_BUTTON) #J.J.
        label = FONT.render("Left Click NEXT", False, WHITE) #J.J.
        SCREEN.blit(label, (565,545)) #J.J.
        
        
    # This is the hallway page, it follows the same page layout as the door page but #J.J.
    # with a different lore list and index. #J.J.
        
    elif PAGE == 'hallway': #J.J.
        SCREEN.blit(HALLWAY_TO_OPTIONS, (0,0)) #J.J.
        
        pygame.draw.rect(SCREEN, BLACK, TEXT_BOX) #J.J.
        text = FONT.render(LORE3[LORE3_INDEX], False, WHITE) #J.J.
        SCREEN.blit(text , (50,535)) #J.J.
        
        pygame.draw.rect(SCREEN, RED, NEXT_BUTTON) #J.J.
        label = FONT.render("Left Click NEXT", False, WHITE) #J.J.
        SCREEN.blit(label, (565,545)) #J.J.
        
#-------------------------------------------------------------------
        
    #Floor 1 door screen. While lore lines are present, the next button #J.J.
    # is present too. On the last line it is replaced by the three door buttons. #J.J.


    elif PAGE == '3 doors': #J.J.
        SCREEN.blit(THREE_DOOR_OPTIONS, (0,0)) #J.J.
        
        pygame.draw.rect(SCREEN, BLACK, TEXT_BOX) #J.J.
        text = FONT.render(LORE4[LORE4_INDEX], False, WHITE) #J.J.
        SCREEN.blit(text , (50,535)) #J.J.
        
        if LORE4_INDEX < len(LORE4)-1 : #J.J.
            pygame.draw.rect(SCREEN, RED, NEXT_BUTTON) #J.J.
            label = FONT.render("Left Click NEXT", False, WHITE) #J.J.
            SCREEN.blit(label, (565,545)) #J.J.
        
        else:
            pygame.draw.rect(SCREEN, BLACK, OPTION1) #J.J.
            label_opt1 = FONT.render("Door 1", False, WHITE) #J.J.
            SCREEN.blit(label_opt1, (75, 215)) #J.J.
        
            pygame.draw.rect(SCREEN, BLACK, OPTION2) #J.J.
            label_opt2 = FONT.render("Door 2", False, WHITE) #J.J.
            SCREEN.blit(label_opt2, (395, 215)) #J.J.
        
            pygame.draw.rect(SCREEN, BLACK, OPTION3) #J.J.
            label_opt3 = FONT.render("Door 3", False, WHITE) #J.J.
            SCREEN.blit(label_opt3, (620, 215)) #J.J.


#--------------the prof page layout!!!- floor 1------------------------

     # All 6 of the professor rooms are the same page layout: #J.J.
     # a) Classroom background scaled #J.J.
     # b) The professor's picture scaled to 200x200, #J.J.
     # c) A black text bar #J.J.
     # d) the recent line of dialogue with "PLAYER_NAME" is changed to the variable #J.J.
     # e) While dialogue is present, the next button is shown #J.J.
     # f) On the last line (the question) it is replaced by the answer the player has typed #J.J.


    elif PAGE == 'Rose Room': #J.J.
        SCREEN.blit(BATTLE_CLASSROOM, (0,0)) #J.J.
        SCREEN.blit(pygame.transform.scale(ROSE, (200, 200)), (300,100)) #J.J.
    
        pygame.draw.rect(SCREEN, BLACK, TEXT_BOX) #J.J.
        line = LOREROSE[LOREROSE_INDEX].replace("PLAYER_NAME", PLAYER_NAME) #J.J.
        text = FONT.render(line, False, WHITE) #J.J.
        SCREEN.blit(text , (50,525)) #J.J.
    
        if LOREROSE_INDEX < len(LOREROSE)-1 : #J.J.
            pygame.draw.rect(SCREEN, RED, NEXT_BUTTON) #J.J.
            label = FONT.render("Left Click NEXT", False, WHITE) #J.J.
            SCREEN.blit(label, (565,535)) #J.J.
    
        else:
            answer = FONT.render("Answer: " + ANSWER_ROSE, False, WHITE) #J.J.
            SCREEN.blit(answer, (50,570)) #J.J.
            
            
    elif PAGE == 'Pendar Room': #J.J.
        SCREEN.blit(BATTLE_CLASSROOM, (0,0)) #J.J.
        SCREEN.blit(pygame.transform.scale(PENDAR, (200, 200)), (300,100)) #J.J.
    
        pygame.draw.rect(SCREEN, BLACK, TEXT_BOX) #J.J.
        line = LOREPENDAR[LOREPENDAR_INDEX].replace("PLAYER_NAME", PLAYER_NAME) #J.J.
        text = FONT.render(line, False, WHITE) #J.J.
        SCREEN.blit(text , (50,525)) #J.J.
    
        if LOREPENDAR_INDEX < len(LOREPENDAR)-1 : #J.J.
            pygame.draw.rect(SCREEN, RED, NEXT_BUTTON) #J.J.
            label = FONT.render("Left Click NEXT", False, WHITE) #J.J.
            SCREEN.blit(label, (565,535)) #J.J.
    
        else:
            answer = FONT.render("Answer: " + ANSWER_PENDAR, False, WHITE) #J.J.
            SCREEN.blit(answer, (50,570)) #J.J.
            
            
    elif PAGE == 'Jordan Room': #J.J.
         SCREEN.blit(BATTLE_CLASSROOM, (0,0)) #J.J. 
         SCREEN.blit(pygame.transform.scale(JORDAN, (200, 200)), (300,100)) #J.J.
    
         pygame.draw.rect(SCREEN, BLACK, TEXT_BOX) #J.J.
         line = LOREJORDAN[LOREJORDAN_INDEX].replace("PLAYER_NAME", PLAYER_NAME) #J.J.
         text = FONT.render(line, False, WHITE) #J.J.
         SCREEN.blit(text , (50,525)) #J.J.
    
         if LOREJORDAN_INDEX < len(LOREJORDAN)-1 : #J.J.
                pygame.draw.rect(SCREEN, RED, NEXT_BUTTON) #J.J.
                label = FONT.render("Left Click NEXT", False, WHITE) #J.J.
                SCREEN.blit(label, (565,535)) #J.J.
    
         else:
             answer = FONT.render("Answer: " + ANSWER_JORDAN, False, WHITE) #J.J.
             SCREEN.blit(answer, (50,570)) #J.J.
            
    
    
    
#----------------hallway v.2---------------------------
    
    # This is the Hallway v.2 page, follows the same page layout as door page but  #J.J.
    # with a different lore list and lore index. #J.J.


    elif PAGE == 'Hallway v.2': #J.J.
        SCREEN.blit(HALLWAY_TO_OPTIONS, (0,0)) #J.J.
        
        pygame.draw.rect(SCREEN, BLACK, TEXT_BOX) #J.J.
        text = FONT.render(LORE5[LORE5_INDEX], False, WHITE) #J.J.
        SCREEN.blit(text , (50,535)) #J.J.
        
        pygame.draw.rect(SCREEN, RED, NEXT_BUTTON) #J.J.
        label = FONT.render("Left Click NEXT", False, WHITE) #J.J.
        SCREEN.blit(label, (565,545)) #J.J.
        
        
#----------------3 doors v.2------------------------------

    #This is the "3 doors v.2" page which is almost identical to #J.J.
    # the "3 door" page. Has its own separate page layout. #J.J.

    elif PAGE == '3 doors v.2': #J.J.
        SCREEN.blit(THREE_DOOR_OPTIONS, (0,0)) #J.J.
    
        pygame.draw.rect(SCREEN, BLACK, TEXT_BOX) #J.J.
        text = FONT.render(LORE4[LORE4_INDEX], False, WHITE) #J.J.
        SCREEN.blit(text , (50,535)) #J.J.
    
        if LORE4_INDEX < len(LORE4)-1 : #J.J.
            pygame.draw.rect(SCREEN, RED, NEXT_BUTTON) #J.J.
            label = FONT.render("Left Click NEXT", False, WHITE) #J.J.
            SCREEN.blit(label, (565,545)) #J.J.

        else:
            pygame.draw.rect(SCREEN, BLACK, OPTION1) #J.J. 
            label_opt1 = FONT.render("Door 1", False, WHITE) #J.J.
            SCREEN.blit(label_opt1, (75, 215)) #J.J.
        
            pygame.draw.rect(SCREEN, BLACK, OPTION2) #J.J.
            label_opt2 = FONT.render("Door 2", False, WHITE) #J.J.
            SCREEN.blit(label_opt2, (395, 215)) #J.J.
        
            pygame.draw.rect(SCREEN, BLACK, OPTION3) #J.J.
            label_opt3 = FONT.render("Door 3", False, WHITE) #J.J.
            SCREEN.blit(label_opt3, (620, 215)) #J.J.



#------------profs on floor 2 battle----------------

    # The professors on floor 2's page layout is almost identical to   #J.J.
    # the floor 1's page layout. Just has professor images and different  #J.J.
    # lore lists. #J.J.

    elif PAGE == 'Mo Room': #J.J.
        SCREEN.blit(BATTLE_CLASSROOM, (0,0)) #J.J.
        SCREEN.blit(pygame.transform.scale(MO, (200, 200)), (300,100)) #J.J.
    
        pygame.draw.rect(SCREEN, BLACK, TEXT_BOX) #J.J.
        line = LOREMO[LOREMO_INDEX].replace("PLAYER_NAME", PLAYER_NAME) #J.J.
        text = FONT.render(line, False, WHITE) #J.J.
        SCREEN.blit(text , (50,525)) #J.J.
    
        if LOREMO_INDEX < len(LOREMO)-1 : #J.J.
            pygame.draw.rect(SCREEN, RED, NEXT_BUTTON) #J.J.
            label = FONT.render("Left Click NEXT", False, WHITE) #J.J.
            SCREEN.blit(label, (565,535)) #J.J.
    
        else:
            answer = FONT.render("Answer: " + ANSWER_MO, False, WHITE) #J.J.
            SCREEN.blit(answer, (50,570)) #J.J.
            
            
    elif PAGE == 'Michael Room': #J.J.
        SCREEN.blit(BATTLE_CLASSROOM, (0,0)) #J.J.
        SCREEN.blit(pygame.transform.scale(MICHAEL, (200, 200)), (300,100)) #J.J.
    
        pygame.draw.rect(SCREEN, BLACK, TEXT_BOX) #J.J.
        line = LOREMICHAEL[LOREMICHAEL_INDEX].replace("PLAYER_NAME", PLAYER_NAME) #J.J.
        text = FONT.render(line, False, WHITE) #J.J.
        SCREEN.blit(text , (50,525)) #J.J.
    
        if LOREMICHAEL_INDEX < len(LOREMICHAEL)-1 : #J.J.
            pygame.draw.rect(SCREEN, RED, NEXT_BUTTON) #J.J.
            label = FONT.render("Left Click NEXT", False, WHITE) #J.J.
            SCREEN.blit(label, (565,535)) #J.J.
    
        else:
            answer = FONT.render("Answer: " + ANSWER_MICHAEL, False, WHITE) #J.J.
            SCREEN.blit(answer, (50,570)) #J.J.
            
            
    elif PAGE == 'Milad Room': #J.J.
         SCREEN.blit(BATTLE_CLASSROOM, (0,0)) #J.J.
         SCREEN.blit(pygame.transform.scale(MILAD, (200, 200)), (300,100)) #J.J.
    
         pygame.draw.rect(SCREEN, BLACK, TEXT_BOX) #J.J.
         line = LOREMILAD[LOREMILAD_INDEX].replace("PLAYER_NAME", PLAYER_NAME) #J.J.
         text = FONT.render(line, False, WHITE) #J.J.
         SCREEN.blit(text , (50,525)) #J.J.
    
         if LOREMILAD_INDEX < len(LOREMILAD)-1 : #J.J.
                pygame.draw.rect(SCREEN, RED, NEXT_BUTTON) #J.J.
                label = FONT.render("Left Click NEXT", False, WHITE) #J.J.
                SCREEN.blit(label, (565,535)) #J.J.
    
         else:
             answer = FONT.render("Answer: " + ANSWER_MILAD, False, WHITE) #J.J.
             SCREEN.blit(answer, (50,570)) #J.J.


    elif PAGE == 'Final Boss Room': # S.K.
        SCREEN.blit(BOSS_STAIRWELL, (0,0)) # S.K.
        SCREEN.blit(pygame.transform.scale(FINAL_BOSS_MILAD, (260, 180)), (270, 140)) # S.K.

        hp_surf = HEADING_FONT.render(f"Your HP: {BOSS_PLAYER_HP}   |   Milad HP: {BOSS_MILAD_HP}", False, RED) # S.K.
        SCREEN.blit(hp_surf, (60, 45)) # S.K.

        status_surf = FONT.render(BOSS_STATUS, False, WHITE) # S.K.
        SCREEN.blit(status_surf, (60, 95)) # S.K.

        pygame.draw.rect(SCREEN, BLACK, TEXT_BOX) # S.K.
        line = LORE_FINAL_BOSS[LORE_FINAL_BOSS_INDEX].replace("PLAYER_NAME", PLAYER_NAME) # S.K.
        SCREEN.blit(FONT.render(line, False, WHITE), (50, 525)) # S.K.

        if LORE_FINAL_BOSS_INDEX < len(LORE_FINAL_BOSS) - 1: # S.K.
            pygame.draw.rect(SCREEN, RED, NEXT_BUTTON) # S.K.
            SCREEN.blit(FONT.render("Left Click NEXT", False, WHITE), (565, 535)) # S.K.
        else: # S.K.
            SCREEN.blit(FONT.render("Answer: " + ANSWER_FINAL_BOSS, False, GREEN), (50, 565)) # S.K.
             
             
             
             
#------------------ending pages--------------------------------------
     
     # This is the stairs page, follows the same page layout as door page but #J.J.
     # with different backgrounds. #J.J.


    elif PAGE == 'the stairs': #J.J.
        SCREEN.blit(ESCAPE_STAIRS, (0,0)) #J.J.
        
        pygame.draw.rect(SCREEN, BLACK, TEXT_BOX) #J.J.
        text = FONT.render(LORE6[LORE6_INDEX], False, WHITE) #J.J.
        SCREEN.blit(text , (50,535)) #J.J.
        
        pygame.draw.rect(SCREEN, RED, NEXT_BUTTON) #J.J.
        label = FONT.render("Left Click NEXT", False, WHITE) #J.J.
        SCREEN.blit(label, (565,545)) #J.J.
        
        
    # This is the Game over page: black screen with the instruction to quit with ESC. #J.J.
        
    elif PAGE == 'GAME OVER': #J.J.
        
        SCREEN.blit(BLACKSCREEN, (0,0)) #J.J.
        
        text = TITLE_FONT.render("GAME OVER", False, RED) #J.J.
        SCREEN.blit(text, (100,80)) #J.J.
        prompt = FONT.render("Press ESC to Exit", False, RED) #J.J.
        SCREEN.blit(prompt, (120,155)) #J.J.

        pygame.draw.rect(SCREEN, GREEN, RESTART_LEVEL_BUTTON) # S.K.
        SCREEN.blit(FONT.render("Restart Level (R)", False, BLACK), (120, 245)) # S.K.
        
        
    # This is the Freedom Page, its the winning screen! #J.J.
    
    elif PAGE == 'Freedom': #J.J.
        SCREEN.blit(FREEDOM, (0,0)) #J.J.
        
        text = HEADING_FONT.render("CONGRATS" , False, BLACK) #J.J.
        SCREEN.blit(text, (100,80)) #J.J.
        
        label = FONT.render("Press ESC to Exit!", False, BLACK) #J.J.
        SCREEN.blit(label, (100, 120)) #J.J.




    # the .flip() method makes sure the page layouts that are coded #J.J.
    # above actually gets displayed onto the players screen. #J.J.
    
    pygame.display.flip() #J.J.

# This is activated in the run == False, it shuts pygame down #J.J.
#and closes the window! #J.J.

pygame.quit() #J.J.