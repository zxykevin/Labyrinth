import pygame as py
import time
import labyrinth
import zeichnen
import labyrinth_zeichnen
import spieler_bewegen
import neustart

def main():
    py.init()
    py.display.set_caption("labyrinth")
    bildschirm = py.display.set_mode((1920,1080))
    
    running =True
    while running == True:
        for event in py.event.get():
            if event.type == py.QUIT:
                running = False

        labyrinth_zeichnen.labyrinth_zeichnen(bildschirm)
        py.display.flip()

main()