# this file contains character names and colors for all characters

# defines the person class, used to track relationship status and mood
init python:
    class Person:
        # initialize person with their name, mood, and starting points (typically "Neutral" and 5)
        def __init__(self, char, name, mood, pts, pray=False):
            self.c = char
            self.name = name
            self.mood = mood
            self.pts = pts
            self.pray = pray
        
        # update relationships when certain choices are made and improve/worsen mood
        def rel_change(self, change):
            self.pts += change
            diff = self.pts - 10
            # mood improves when 10pts earned, maxes at "Excellent"
            if diff >= 0 and self.mood < 4:
                self.mood += 1
                self.pts = diff
            # mood worsens when below 0, maxes at "Terrible"
            if diff < 0 and self.mood > 0:
                self.mood -= 1
                self.pts = abs(diff)

        # hard set a relationship status when strong opinions are made
        # sets points to zero
        def rel_set(self, status):
            # just in case i forget the bounds and set something weird, default to bounds
            if status < 0:
                status = 0
            if status > 4:
                status = 4

            # reset points on relationship set
            self.mood = status
            self.pts = 0

# define characters
define d = Character("Driver")  # strictly not dateable
default r = Person(Character("Father Roman", color="d30000"), "Father Roman", 2, 5)
default p = Person(Character("Plant", color="0b6623"), "Plant", 5, 5)    # relationship/mood shouldn't be able to change
default l = Person(Character("Dean Cardinal Leo", color="34623f"), "Dean Cardinal Leo", 1, 3)
default b = Person(Character("Cardinal Bruce", color="79baec"), "Cardinal Bruce", 1, 2)
default c = Person(Character("Cardinal Christine"), "Cardinal Christine", 2, 5)
default n = Person(Character("Sister Nini"), "Sister Nini", 4, 1)
