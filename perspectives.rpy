# this file contains character names and colors for all characters

# defines the perspective class, used to track relationship status and mood

init python:
    class Perspective:
        def __init__(self, name, description):
            self.name = name
            self.description = description

default perspective_openminded = Perspective("Open-Minded", "You can gain Perspectives of any kind.")
default perspective_plant = Perspective("Plant", "You can become silent and stoic as the potted plant.")
default perspective_unorthodox = Perspective("Unorthodox", "From an old partner in prayer.\nYou question the fundamental assumptions of your spirituality.")
default perspective_intimate = Perspective("Prayerful Intimacy", "You hold a strong reverence for the intimacy of prayer.")
