# The script of the game goes in this file.

# characters should be defined in the characters file (scripts folder)

# define starting variables for the game to start
default day_number = 0
default perspectives = []
default relationships = []

# define relationship statuses
define moods = ["Terrible", "Poor", "Neutral", "Good", "Excellent", "..."]

# define screen values
define SCREEN_X = 650
define SCREEN_Y = 750

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    # scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    # show eileen happy

    # These display lines of dialogue.

    # set up journal, make sure it's not accessible until the tutorial section
    $ journal_unlocked = False
    show screen journal_opener

    # perform intro sequence
    call intro

    # perform onboarding sequence
    call tutorial

    # perform day 1 sequence
    call day1

    stop music
    scene bg black with dissolve
    centered "Thank you for playing this demo.\nPlease comment any feedback on my itch.io page!"

    # perform day 2 sequence
    # call day2

    # This ends the game.

    return
