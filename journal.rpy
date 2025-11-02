# this is the file that contains the journal screen for P2

screen journal:
    modal False # allow the game to continue running in the background while the journal is up

    # make relationships string
    $ curr_rels = "{size=*1.5}{b}Day [day_number]{/b}{/size}\n{b}Relationships{/b}:\n\n"
    for char in relationships:
        $ curr_rels += char.name + " –– " + moods[char.mood] + "\n\n"

    # make perspectives string
    $ curr_perspectives = "{b}Perspectives{/b}:\n\n"
    for pers in perspectives:
        $ curr_perspectives += pers.name + " ––\n" + pers.description + "\n\n"

    hbox:
        # align boxes
        align (0.5, 0.1)
        spacing 20

        # left frame
        frame:
            align (0.5, 0.5)
            padding (50, 50)
            xysize(SCREEN_X,SCREEN_Y)
            text curr_rels xalign 0.0 yalign 0.1

        # right frame
        frame:
            align (0.5, 0.5)
            padding (50, 50)
            xysize(SCREEN_X,SCREEN_Y)
            # add scrollwheel if they get too many perspectives, im too lazy to make a second page atm
            viewport:
                scrollbars "vertical"
                mousewheel True
                text curr_perspectives xalign 0.0 yalign 0.1
