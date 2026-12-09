import pygame as py
import labyrinth

def labyrinth_zeichnen(bildschirm):
    karte = labyrinth.labyrinth
    for y in range(len(karte)):
        for x in range (len(karte[y])):
            wert =karte[y][x]
            if wert == 0:
                farbe = (255,255,255)
            elif wert == 1:
                farbe = (0,0,0)
            elif wert == 2:
                farbe = (0,0,255)
            else:
                farbe = (0,255,0)
            py.draw.rect(bildschirm,(farbe),(x * 30, y *30, 30, 30))
    