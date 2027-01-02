import pygame as py
import time
import labyrinth
import zeichnen
import spieler_bewegen
import neustart

def main():
    py.init()
    py.display.set_caption("labyrinth")
    bildschirm = py.display.set_mode((1920,1080))
    neustart.neustart()

    running =True
    while running == True:
        for event in py.event.get():
            if event.type == py.QUIT:
                running = False
            elif event.type == py.KEYDOWN:
                spieler_bewegen.spieler_bewegen(event.key)

        zeichnen.zeichnen(bildschirm)
        py.display.flip()

main()