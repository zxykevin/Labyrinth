import pygame as py
import labyrinth

def labyrinth_zeichnen(bildschirm):
    karte = labyrinth.labyrinth
    pixel_size=labyrinth.pixel_size

    for y, zeile in enumerate(karte):
        for x, wert in enumerate(zeile):
            if wert == 0:
                farbe = (255,255,255)
            elif wert == 1:
                farbe = (0,0,0)
            elif wert == 2:
                farbe = (0,0,255)
            else:
                farbe = (0,255,0)

            rect = py.Rect(x*pixel_size,y*pixel_size,pixel_size,pixel_size)
            py.draw.rect(bildschirm,farbe,rect)
    